# -*- coding: utf-8 -*-
import re
from verbs_a import VERBS_A
from verbs_b import VERBS_B

DROP = {"shave", "comb", "dig", "score", "rent", "whisper", "collect",
        "boil", "mix", "tidy", "chat", "switch", "spell", "sign", "press"}
VERBS = sorted([v for v in (VERBS_A + VERBS_B) if v[0] not in DROP],
                key=lambda x: x[0])
assert len(VERBS) == 200, len(VERBS)

# ---------- -ing forms ----------
ING_EXC = {
    "be": "being", "see": "seeing", "agree": "agreeing", "lie": "lying",
    "travel": "travelling", "begin": "beginning", "forget": "forgetting",
    "prefer": "preferring", "picnic": "picnicking", "visit": "visiting",
    "open": "opening", "listen": "listening", "happen": "happening",
    "offer": "offering", "answer": "answering", "enter": "entering",
    "remember": "remembering", "water": "watering", "iron": "ironing",
    "order": "ordering", "deliver": "delivering", "wander": "wandering",
    "cover": "covering", "gather": "gathering", "borrow": "borrowing",
    "follow": "following", "allow": "allowing", "show": "showing",
    "grow": "growing", "know": "knowing", "throw": "throwing",
    "focus": "focusing", "limit": "limiting", "profit": "profiting",
}
VOW = "aeiou"


def ing_form(v):
    if v in ING_EXC:
        return ING_EXC[v]
    if v.endswith("ie"):
        return v[:-2] + "ying"
    if v.endswith("e") and not v.endswith(("ee", "oe", "ye")):
        return v[:-1] + "ing"
    groups = len(re.findall(r"[aeiouy]+", v))
    if (len(v) >= 3 and v[-1] not in "wxy" and v[-1] not in VOW
            and v[-2] in VOW and v[-3] not in VOW and groups == 1):
        return v + v[-1] + "ing"
    return v + "ing"


# ---------- colours ----------
C_PS = "#1B7F3B"     # Present Simple – green
C_PC = "#7B1FA2"     # Present Continuous – purple
C_PREP = "#D32F2F"   # prepositions – red
C_TIME = "#00838F"   # time – teal
C_GREY = "#9E9E9E"
C_MARK = "#BDBDBD"

SIMPLE_T = ["every morning", "every day", "on Mondays", "every evening",
            "twice a week", "every Saturday", "at 8 o'clock every day",
            "every night", "every weekend", "on Fridays"]
CONT_T = ["now", "at the moment", "right now", "today", "this morning",
          "now", "at the moment", "this week", "right now", "today"]

STATIVE = {"be", "know", "believe", "understand", "want", "need", "like",
           "love", "hear", "see", "remember", "forget", "agree", "notice",
           "hurt"}


def poss(t, p):
    return t.replace("{p}", p)


def prep_html(p):
    return '<font color="%s"><b>%s</b></font>' % (C_PREP, p)


def time_html(t):
    return '<font color="%s">%s</font>' % (C_TIME, t)


def vp(colour, text):
    return '<font color="%s"><b>%s</b></font>' % (colour, text)


def mark(sym, colour=C_MARK):
    return '<font color="%s" size="7"><b>%s</b></font> ' % (colour, sym)


def tail(obj, prep, prep_obj, time, p):
    out = []
    if obj:
        out.append(poss(obj, p))
    out.append(prep_html(prep))
    out.append(poss(prep_obj, p))
    out.append(time_html(time))
    return " ".join(out)


def build_rows(i, v):
    verb, past, s_form, ru, obj, prep, prep_obj = v
    ing = ing_form(verb)
    sing = (i % 2 == 0)
    subj, subj_l, p = ("She", "she", "her") if sing else ("They", "they", "their")
    t_s = SIMPLE_T[i % len(SIMPLE_T)]
    t_c = CONT_T[i % len(CONT_T)]
    body_s = tail(obj, prep, prep_obj, t_s, p)
    body_c = tail(obj, prep, prep_obj, t_c, p)

    # ---- Present Simple ----
    if verb == "be":
        be_p = "is" if sing else "are"
        be_n = "isn't" if sing else "aren't"
        pos = "%s %s %s" % (subj, vp(C_PS, be_p), body_s)
        neg = "%s %s %s" % (subj, vp(C_PS, be_n), body_s)
        que = "%s %s %s?" % (vp(C_PS, be_p.capitalize()), subj_l, body_s)
    else:
        base = s_form if sing else verb
        aux_n = "doesn't" if sing else "don't"
        aux_q = "Does" if sing else "Do"
        pos = "%s %s %s" % (subj, vp(C_PS, base), body_s)
        neg = "%s %s %s" % (subj, vp(C_PS, aux_n + " " + verb), body_s)
        que = "%s %s %s %s?" % (vp(C_PS, aux_q), subj_l, vp(C_PS, verb), body_s)
    simple = [mark("+") + pos + ".", mark("–") + neg + ".", mark("?") + que]

    # ---- Present Continuous ----
    if verb in STATIVE:
        cont = ['<font color="%s">state verb — в Present Continuous '
                'не употребляется:</font>' % C_GREY,
                '<font color="%s">✗ %s %s %s ...</font>'
                % ("#D32F2F", subj, "is" if sing else "are", ing),
                '<font color="%s">✓ %s %s ...</font>'
                % (C_PS, subj, s_form if sing else verb)]
    else:
        be_p = "is" if sing else "are"
        be_n = "isn't" if sing else "aren't"
        pos = "%s %s %s" % (subj, vp(C_PC, be_p + " " + ing), body_c)
        neg = "%s %s %s" % (subj, vp(C_PC, be_n + " " + ing), body_c)
        que = "%s %s %s %s?" % (vp(C_PC, be_p.capitalize()), subj_l,
                                vp(C_PC, ing), body_c)
        cont = [mark("+") + pos + ".", mark("–") + neg + ".", mark("?") + que]

    return simple, cont

# ---------- irregular verbs ----------
V3 = {
    "be": "been", "become": "become", "begin": "begun", "break": "broken",
    "bring": "brought", "build": "built", "buy": "bought", "catch": "caught",
    "choose": "chosen", "come": "come", "cut": "cut", "do": "done",
    "draw": "drawn", "drink": "drunk", "drive": "driven", "eat": "eaten",
    "fall": "fallen", "feed": "fed", "feel": "felt", "find": "found",
    "fly": "flown", "forget": "forgotten", "get": "got", "give": "given",
    "go": "gone", "grow": "grown", "hang": "hung", "have": "had",
    "hear": "heard", "hit": "hit", "hold": "held", "hurt": "hurt",
    "keep": "kept", "know": "known", "leave": "left", "lend": "lent",
    "let": "let", "lie": "lain", "lose": "lost", "make": "made",
    "meet": "met", "pay": "paid", "put": "put", "read": "read",
    "ride": "ridden", "ring": "rung", "run": "run", "say": "said",
    "see": "seen", "sell": "sold", "send": "sent", "set": "set",
    "sing": "sung", "sit": "sat", "sleep": "slept", "speak": "spoken",
    "spend": "spent", "stand": "stood", "swim": "swum", "take": "taken",
    "teach": "taught", "tell": "told", "think": "thought", "throw": "thrown",
    "understand": "understood", "wake": "woken", "wear": "worn",
    "win": "won", "write": "written",
}
C_PAST = "#1565C0"   # Past Simple
C_IRR = "#E08A2E"   # marker colour for irregular verbs


def regular_past(v):
    if v.endswith("e"):
        return v + "d"
    if v.endswith("y") and len(v) > 1 and v[-2] not in "aeiou":
        return v[:-1] + "ied"
    groups = len(re.findall(r"[aeiouy]+", v))
    if (len(v) >= 3 and v[-1] not in "wxy" and v[-1] not in VOW
            and v[-2] in VOW and v[-3] not in VOW and groups == 1):
        return v + v[-1] + "ed"
    return v + "ed"


def irregular(v):
    """('went', 'gone') for irregular verbs, None for regular ones."""
    verb, past = v[0], v[1]
    if past == regular_past(verb) or verb not in V3:
        return None
    return past, V3[verb]


IRREGULARS = [v[0] for v in VERBS if irregular(v)]


PAST_T = ["yesterday", "last night", "two days ago", "last Monday",
          "at 7 o'clock yesterday", "last weekend", "yesterday morning",
          "last summer", "an hour ago", "last Friday"]


def build_past(i, v):
    """Past Simple: + / - / ?"""
    verb, past, s_form, ru, obj, prep, prep_obj = v
    sing = (i % 2 == 0)
    subj, subj_l, p = ("She", "she", "her") if sing else ("They", "they", "their")
    body = tail(obj, prep, prep_obj, PAST_T[i % len(PAST_T)], p)
    if verb == "be":
        was = "was" if sing else "were"
        wasn = "wasn't" if sing else "weren't"
        pos = "%s %s %s" % (subj, vp(C_PAST, was), body)
        neg = "%s %s %s" % (subj, vp(C_PAST, wasn), body)
        que = "%s %s %s?" % (vp(C_PAST, was.capitalize()), subj_l, body)
    else:
        pos = "%s %s %s" % (subj, vp(C_PAST, past), body)
        neg = "%s %s %s" % (subj, vp(C_PAST, "didn't " + verb), body)
        que = "%s %s %s %s?" % (vp(C_PAST, "Did"), subj_l, vp(C_PAST, verb), body)
    return [mark("+") + pos + ".", mark("\u2013") + neg + ".", mark("?") + que]
