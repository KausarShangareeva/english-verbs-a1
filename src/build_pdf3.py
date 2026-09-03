# -*- coding: utf-8 -*-
import math
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Table,
                                TableStyle, Paragraph, Spacer, Flowable)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

import core
from core import (VERBS, build_rows, build_past, irregular, C_PS, C_PC,
                  C_PAST, C_PREP, C_TIME, C_GREY, C_IRR)

D = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DJ", D + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DJ-B", D + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DJ-I", D + "DejaVuSans-Oblique.ttf"))
pdfmetrics.registerFontFamily("DJ", normal="DJ", bold="DJ-B", italic="DJ-I")

PAGE = landscape(A4)
LM = RM = 10 * mm
TM = BM = 10 * mm
AVAIL = PAGE[0] - LM - RM

LEVELS = [("A1", "~100", "~500"), ("A2", "~200", "~1 000 – 1 500"),
          ("B1", "~350", "~2 500"), ("B2", "~600", "~4 000")]


class Wheel(Flowable):
    """Ring of 200 empty segments — one per verb, to colour in by hand."""

    def __init__(self, width, d=54 * mm):
        Flowable.__init__(self)
        self.width = width
        self.d = d
        self.height = d

    def draw(self):
        c = self.canv
        cx, cy = self.width / 2.0, self.d / 2.0
        r_out, r_in = self.d / 2.0, self.d / 2.0 - 7 * mm
        c.setLineWidth(0.35)
        c.setStrokeColor(colors.HexColor("#C9D2D6"))
        n = 200
        for i in range(n):
            a0 = math.radians(90 - (i + 0.16) * 360.0 / n)
            a1 = math.radians(90 - (i + 0.84) * 360.0 / n)
            p = c.beginPath()
            p.moveTo(cx + r_in * math.cos(a0), cy + r_in * math.sin(a0))
            p.lineTo(cx + r_out * math.cos(a0), cy + r_out * math.sin(a0))
            p.arcTo(cx - r_out, cy - r_out, cx + r_out, cy + r_out,
                    math.degrees(a0), math.degrees(a1 - a0))
            p.lineTo(cx + r_in * math.cos(a1), cy + r_in * math.sin(a1))
            p.arcTo(cx - r_in, cy - r_in, cx + r_in, cy + r_in,
                    math.degrees(a1), math.degrees(a0 - a1))
            p.close()
            c.drawPath(p, stroke=1, fill=0)
        c.setFillColor(colors.HexColor("#37474F"))
        c.setFont("DJ-B", 20)
        c.drawCentredString(cx, cy + 3, "___ / 200")
        c.setFont("DJ-B", 13)
        c.setFillColor(colors.HexColor(C_PS))
        c.drawCentredString(cx, cy - 14, "A1")
        c.setFont("DJ", 6.5)
        c.setFillColor(colors.HexColor("#9E9E9E"))
        c.drawCentredString(cx, cy - 25, "выученные глаголы")


class Box(Flowable):
    """Printable checkbox."""

    def __init__(self, s=7.5):
        Flowable.__init__(self)
        self.width = s
        self.height = s
        self.s = s

    def draw(self):
        c = self.canv
        c.setLineWidth(0.6)
        c.setStrokeColor(colors.HexColor("#90A4AE"))
        c.roundRect(0, 0, self.s, self.s, 1.4, stroke=1, fill=0)


st_verb = ParagraphStyle("verb", fontName="DJ-B", fontSize=9, leading=11.5,
                         textColor=colors.HexColor("#1A1A1A"))
st_ru = ParagraphStyle("ru", fontName="DJ", fontSize=7.1, leading=9.4,
                       textColor=colors.HexColor(C_GREY))
st_ex = ParagraphStyle("ex", fontName="DJ", fontSize=6.9, leading=9.8,
                       textColor=colors.HexColor("#212121"))
st_head = ParagraphStyle("head", fontName="DJ-B", fontSize=8.5, leading=11,
                         textColor=colors.white)
st_num = ParagraphStyle("n", fontName="DJ", fontSize=7, leading=9,
                        textColor=colors.HexColor("#BDBDBD"))
st_title = ParagraphStyle("title", fontName="DJ-B", fontSize=16, leading=20,
                          alignment=1, textColor=colors.HexColor("#1A1A1A"))
st_sub = ParagraphStyle("sub", fontName="DJ", fontSize=8, leading=12,
                        textColor=colors.HexColor("#616161"))
st_subc = ParagraphStyle("subc", parent=st_sub, alignment=1)
st_cell = ParagraphStyle("cell", fontName="DJ", fontSize=7.5, leading=10,
                         alignment=1, textColor=colors.HexColor("#37474F"))
st_cellb = ParagraphStyle("cellb", parent=st_cell, fontName="DJ-B")

W = [15, 22, 86, 68]
rest = AVAIL - sum(W)
W += [rest / 3.0] * 3

head = [Paragraph("✓", st_head), Paragraph("#", st_head),
        Paragraph("VERB", st_head), Paragraph("ПЕРЕВОД", st_head),
        Paragraph('<font color="#A5D6A7">PRESENT SIMPLE</font>', st_head),
        Paragraph('<font color="#E1BEE7">PRESENT CONTINUOUS</font>', st_head),
        Paragraph('<font color="#90CAF9">PAST SIMPLE</font>', st_head)]

st_letter = ParagraphStyle("letter", fontName="DJ-B", fontSize=9, leading=11,
                           textColor=colors.HexColor("#607D8B"))

rows = [head]
dividers = []
zebra = []
cur = None
shade = False
for i, v in enumerate(VERBS):
    if v[0][0] != cur:
        cur = v[0][0]
        dividers.append(len(rows))
        rows.append([Paragraph(cur.upper(), st_letter), "", "", "", "", "", ""])
        shade = False
    s, c = build_rows(i, v)
    pa = build_past(i, v)
    if shade:
        zebra.append(len(rows))
    shade = not shade
    irr = irregular(v)
    if irr:
        vcell = ('<font color="%s">\u25cf</font> %s<br/>'
                 '<font face="DJ" size="6" color="#B0B0B0">%s · %s · %s</font>'
                 % (C_IRR, v[0], v[0], irr[0], irr[1]))
    else:
        vcell = v[0]
    rows.append([Box(), Paragraph(str(i + 1), st_num),
                 Paragraph(vcell, st_verb), Paragraph(v[3], st_ru),
                 Paragraph("<br/>".join(s), st_ex),
                 Paragraph("<br/>".join(c), st_ex),
                 Paragraph("<br/>".join(pa), st_ex)])

style = [
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#37474F")),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("ALIGN", (0, 1), (0, -1), "CENTER"),
    ("FONTNAME", (0, 0), (-1, -1), "DJ"),
    ("LEFTPADDING", (0, 0), (-1, -1), 4),
    ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ("TOPPADDING", (0, 0), (-1, -1), 3.5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
    ("TOPPADDING", (0, 1), (0, -1), 5),
    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#E0E0E0")),
]
for r in zebra:
    style.append(("BACKGROUND", (0, r), (-1, r), colors.HexColor("#FAFAFA")))
for r in dividers:
    style += [("SPAN", (0, r), (-1, r)),
              ("BACKGROUND", (0, r), (-1, r), colors.HexColor("#ECEFF1")),
              ("ALIGN", (0, r), (0, r), "LEFT"),
              ("TOPPADDING", (0, r), (-1, r), 2),
              ("BOTTOMPADDING", (0, r), (-1, r), 2)]

table = Table(rows, colWidths=W, repeatRows=1)
table.setStyle(TableStyle(style))

# ---- levels hint ----
lv_rows = [[Paragraph("УРОВЕНЬ", st_cellb), Paragraph("ГЛАГОЛОВ", st_cellb),
            Paragraph("СЛОВ ВСЕГО", st_cellb)]]
for lv, vb, wd in LEVELS:
    lv_rows.append([Paragraph(lv, st_cellb), Paragraph(vb, st_cell),
                    Paragraph(wd, st_cell)])
lv_tbl = Table(lv_rows, colWidths=[62, 62, 88])
lv_tbl.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#ECEFF1")),
    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CFD8DC")),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("TOPPADDING", (0, 0), (-1, -1), 2.5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
]))

hint = Paragraph(
    "<b>Сколько глаголов нужно для уровня</b><br/>"
    "Ориентиры приблизительные: официального списка не существует, "
    "разные источники дают разные цифры. «Глаголов» — активный запас, "
    "то есть те, которые ты можешь сама употребить в речи.<br/>"
    "Эти 200 глаголов полностью закрывают A1 и дают около половины "
    "глагольной базы A2.", st_sub)

top = Table([[hint, lv_tbl]], colWidths=[AVAIL * 0.55, AVAIL * 0.45])
top.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                         ("LEFTPADDING", (0, 0), (-1, -1), 0),
                         ("RIGHTPADDING", (0, 0), (-1, -1), 12)]))

legend = ('<font color="%s"><b>Present Simple</b></font> &nbsp;|&nbsp; '
          '<font color="%s"><b>Present Continuous</b></font> &nbsp;|&nbsp; '
          '<font color="%s"><b>Past Simple</b></font> &nbsp;|&nbsp; '
          '<font color="%s"><b>предлоги</b></font> &nbsp;|&nbsp; '
          '<font color="%s">время</font> &nbsp;|&nbsp; '
          '<font color="%s">перевод</font> &nbsp;&nbsp; '
          '<b>+</b> утверждение &nbsp; <b>–</b> отрицание &nbsp; <b>?</b> вопрос'
          ' &nbsp;&nbsp; <font color="%s">\u25cf</font> неправильный глагол '
          '(V1 · V2 · V3)'
          % (C_PS, C_PC, C_PAST, C_PREP, C_TIME, C_GREY, C_IRR))

story = [
    Paragraph("200 глаголов A1 — Present Simple, Present Continuous, Past Simple",
              st_title),
    Spacer(1, 3 * mm),
    Wheel(AVAIL),
    Spacer(1, 2 * mm),
    Paragraph("Закрашивай один сегмент кольца за каждый выученный глагол.",
              st_subc),
    Spacer(1, 5 * mm),
    top,
    Spacer(1, 5 * mm),
    Paragraph(legend, st_sub),
    Spacer(1, 3 * mm),
    table,
]


def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFont("DJ", 7)
    canvas.setFillColor(colors.HexColor("#9E9E9E"))
    canvas.drawRightString(PAGE[0] - RM, 5 * mm, "%d" % doc.page)
    canvas.drawString(LM, 5 * mm,
                      "200 verbs · Present Simple / Continuous / Past Simple · A1")
    canvas.restoreState()


doc = BaseDocTemplate("../200_verbs_present_A1.pdf",
                      pagesize=PAGE, leftMargin=LM, rightMargin=RM,
                      topMargin=TM, bottomMargin=BM,
                      title="200 verbs - Present Simple, Continuous, Past Simple (A1)")
frame = Frame(LM, BM, AVAIL, PAGE[1] - TM - BM, id="f", leftPadding=0,
              rightPadding=0, topPadding=0, bottomPadding=0)
doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=on_page)])
doc.build(story)
print("pdf ok")
