# -*- coding: utf-8 -*-
import io, json
from core import VERBS, build_rows, build_past, irregular

def fix(t):
    for m in ("+", "\u2013", "?"):
        t = t.replace('<font color="#BDBDBD" size="7"><b>%s</b></font> ' % m,
                      '<span class="mk">%s</span>' % m)
    return t


cards = []
for i, v in enumerate(VERBS):
    s, c = build_rows(i, v)
    pa = build_past(i, v)
    irr = irregular(v)
    cards.append({"n": i + 1, "v": v[0], "ru": v[3],
                  "irr": ("%s · %s · %s" % (v[0], irr[0], irr[1])) if irr else "",
                  "s": fix("<br>".join(s)), "c": fix("<br>".join(c)),
                  "p": fix("<br>".join(pa))})

DATA = json.dumps(cards, ensure_ascii=False)

HTML = """<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>200 глаголов A1 — Present Simple, Continuous, Past Simple</title>
<link rel="icon" href="data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2064%2064%22%3E%3Crect%20width%3D%2264%22%20height%3D%2264%22%20rx%3D%2214%22%20fill%3D%22%231B7F3B%22%2F%3E%3Ctext%20x%3D%2232%22%20y%3D%2244%22%20text-anchor%3D%22middle%22%20fill%3D%22%23ffffff%22%20font-family%3D%22Nunito%2CVerdana%2CArial%2Csans-serif%22%20font-size%3D%2231%22%20font-weight%3D%22700%22%20letter-spacing%3D%22-1%22%3EA1%3C%2Ftext%3E%3C%2Fsvg%3E">
<link rel="apple-touch-icon" href="data:image/png;base64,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">
<meta name="theme-color" content="#1B7F3B">
<meta name="apple-mobile-web-app-title" content="200 verbs A1">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Nunito:wght@400;600;700&display=swap" rel="stylesheet">
<style>
:root{
  --ps:#1B7F3B; --pc:#7B1FA2; --past:#1565C0; --prep:#D32F2F; --time:#00838F;
  --ink:#2E3B40; --grey:#9E9E9E; --line:#E4E9EB;
  --bg:#FBF9F6; --card:#FFFFFF; --mint:#EAF4EE;
}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);
     font-family:'Nunito',system-ui,sans-serif;font-size:13px}
header{position:sticky;top:0;z-index:20;background:rgba(251,249,246,.96);
  backdrop-filter:blur(6px);border-bottom:1px solid var(--line);
  padding:10px 14px}
.hwrap{max-width:1200px;margin:0 auto;display:flex;align-items:center;
  gap:22px;justify-content:center;flex-wrap:wrap}
h1{font-family:'Cormorant Garamond',serif;font-size:19px;margin:0 0 2px;
   font-weight:700;text-align:center;width:100%}
.sub{text-align:center;width:100%;color:var(--grey);font-size:11px;margin-bottom:8px}
.ring{position:relative;width:104px;height:104px;flex:0 0 auto}
.ring svg{transform:rotate(-90deg)}
.ring .center{position:absolute;inset:0;display:flex;flex-direction:column;
  align-items:center;justify-content:center;gap:1px}
.big{font-family:'Cormorant Garamond',serif;font-size:24px;font-weight:700;line-height:1}
.of{font-size:9.5px;color:var(--grey)}
.lvl{font-weight:700;color:var(--ps);font-size:13px;letter-spacing:.5px;margin-top:2px}
.next{font-size:9.5px;color:var(--grey);text-align:center;margin-top:6px}
table.lv{border-collapse:collapse;font-size:11px;background:var(--card)}
table.lv th,table.lv td{border:1px solid var(--line);padding:2px 8px;text-align:center}
table.lv th{background:#EFF3F4;font-weight:700;font-size:10px}
table.lv td.l{font-weight:700}
table.lv tr.on td{background:var(--mint)}
.note{font-size:11px;color:var(--grey);max-width:280px;line-height:1.45}
button{font-family:inherit;font-size:12px;border:1px solid var(--line);
  background:var(--card);color:var(--grey);border-radius:8px;padding:6px 12px;
  cursor:pointer}
button:hover{color:var(--ink)}
main{max-width:1200px;margin:12px auto 40px;padding:0 12px}
.ltr{font-family:'Cormorant Garamond',serif;font-size:15px;font-weight:700;
  color:#78909C;margin:10px 0 4px 4px;letter-spacing:1px}
.legend{font-size:10.5px;color:var(--grey);margin:0 0 8px;text-align:center}
.row{display:grid;grid-template-columns:26px 118px 1fr 1fr 1fr;gap:10px;
  background:var(--card);border:1px solid var(--line);border-radius:9px;
  padding:6px 10px;margin-bottom:5px;align-items:start}
.row.done{background:var(--mint);border-color:#CFE4D8}
.row.done .verb{text-decoration:line-through;text-decoration-color:#A9C9B7}
.cb{width:16px;height:16px;accent-color:#1B7F3B;cursor:pointer;margin-top:1px}
.num{font-size:9px;color:#CBD3D6;margin-top:1px}
.verb{font-weight:700;font-size:13.5px}
.dot{display:inline-block;width:7px;height:7px;border-radius:50%;
  background:#E08A2E;margin-right:5px;vertical-align:middle}
.forms{font-size:9.5px;color:#B4BCBF;line-height:1.3;margin:1px 0 1px 12px}
.ru{font-size:10.5px;color:var(--grey);line-height:1.3}
.ex{font-size:11.5px;line-height:1.5}
.mk{color:#BDBDBD;font-weight:700;font-size:10px;margin-right:4px}
.tag{font-size:8.5px;letter-spacing:.5px;font-weight:700;display:block;
  margin-bottom:1px;text-transform:uppercase}
.tag.s{color:var(--ps)} .tag.c{color:var(--pc)} .tag.p{color:var(--past)}
@media(max-width:820px){
  .row{grid-template-columns:30px 1fr;gap:8px}
  .row>div.exwrap{grid-column:2}
}
</style>
</head>
<body>
<header>
  <h1>200 глаголов A1 — Present Simple · Present Continuous · Past Simple</h1>
  <div class="sub">Отмечай галочкой глагол, который знаешь во всех девяти формах</div>
  <div class="hwrap">
    <div>
      <div class="ring">
        <svg width="104" height="104">
          <circle cx="52" cy="52" r="45" fill="none" stroke="#E8EDEF" stroke-width="9"></circle>
          <circle id="arc" cx="52" cy="52" r="45" fill="none" stroke="#1B7F3B"
            stroke-width="9" stroke-linecap="round"
            stroke-dasharray="282.7" stroke-dashoffset="282.7"
            style="transition:stroke-dashoffset .5s ease, stroke .5s ease"></circle>
        </svg>
        <div class="center">
          <div class="big" id="cnt">0</div>
          <div class="of">из 200</div>
          <div class="lvl" id="lvl">A1</div>
        </div>
      </div>
      <div class="next" id="next"></div>
    </div>
    <div>
      <table class="lv">
        <tr><th>Уровень</th><th>Глаголов</th><th>Слов всего</th></tr>
        <tr id="r-a1"><td class="l">A1</td><td>~100</td><td>~500</td></tr>
        <tr id="r-a2"><td class="l">A2</td><td>~200</td><td>~1 000 – 1 500</td></tr>
        <tr id="r-b1"><td class="l">B1</td><td>~350</td><td>~2 500</td></tr>
        <tr id="r-b2"><td class="l">B2</td><td>~600</td><td>~4 000</td></tr>
      </table>
    </div>
  </div>
</header>

<main>
  <div class="legend">
    <b style="color:var(--ps)">Present Simple</b> &nbsp;|&nbsp;
    <b style="color:var(--pc)">Present Continuous</b> &nbsp;|&nbsp;
    <b style="color:var(--past)">Past Simple</b> &nbsp;|&nbsp;
    <b style="color:var(--prep)">предлоги</b> &nbsp;|&nbsp;
    <span style="color:var(--time)">время</span> &nbsp;&nbsp;
    <b>+</b> утверждение &nbsp; <b>–</b> отрицание &nbsp; <b>?</b> вопрос &nbsp;&nbsp;
    <i class="dot"></i> неправильный глагол (V1 · V2 · V3)
  </div>
  <div id="list"></div>
</main>

<script>
const DATA = __DATA__;
const KEY = 'verbs200_present_a1';
let done = {};
try { done = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch(e) { done = {}; }
function save(){ try { localStorage.setItem(KEY, JSON.stringify(done)); } catch(e){} }

const list = document.getElementById('list');
let letter = '';
list.innerHTML = DATA.map(d => {
  let head = '';
  const L = d.v[0].toUpperCase();
  if (L !== letter) { letter = L; head = `<div class="ltr">${L}</div>`; }
  return head + `
  <div class="row" id="row${d.n}">
    <div><input type="checkbox" class="cb" data-n="${d.n}"><div class="num">${d.n}</div></div>
    <div><div class="verb">${d.irr ? '<i class="dot"></i>' : ''}${d.v}</div>
      ${d.irr ? `<div class="forms">${d.irr}</div>` : ''}
      <div class="ru">${d.ru}</div></div>
    <div class="exwrap"><span class="tag s">Present Simple</span><div class="ex">${d.s}</div></div>
    <div class="exwrap"><span class="tag c">Present Continuous</span><div class="ex">${d.c}</div></div>
    <div class="exwrap"><span class="tag p">Past Simple</span><div class="ex">${d.p}</div></div>
  </div>`;
}).join('');

const CIRC = 2 * Math.PI * 45;
function level(n){
  if (n >= 200) return ['A2', 'глагольная база A1 закрыта полностью'];
  if (n >= 100) return ['A1 ✓', (200 - n) + ' до глагольной базы A2'];
  return ['A1', (100 - n) + ' до глагольной базы A1'];
}
function render(){
  const n = Object.values(done).filter(Boolean).length;
  document.getElementById('cnt').textContent = n;
  const arc = document.getElementById('arc');
  arc.setAttribute('stroke-dashoffset', CIRC * (1 - n / 200));
  const [lv, msg] = level(n);
  arc.setAttribute('stroke', n >= 200 ? '#7B1FA2' : '#1B7F3B');
  document.getElementById('lvl').textContent = lv;
  document.getElementById('lvl').style.color = n >= 200 ? '#7B1FA2' : '#1B7F3B';
  document.getElementById('next').textContent = msg;
  document.getElementById('r-a1').className = n < 100 ? 'on' : '';
  document.getElementById('r-a2').className = (n >= 100) ? 'on' : '';
}
document.querySelectorAll('.cb').forEach(cb => {
  const n = cb.dataset.n;
  cb.checked = !!done[n];
  if (cb.checked) document.getElementById('row' + n).classList.add('done');
  cb.addEventListener('change', () => {
    done[n] = cb.checked;
    document.getElementById('row' + n).classList.toggle('done', cb.checked);
    save(); render();
  });
});
render();
</script>
</body>
</html>
"""

io.open('../200_verbs_tracker.html', 'w',
        encoding='utf-8').write(HTML.replace('__DATA__', DATA))
print('html ok')
