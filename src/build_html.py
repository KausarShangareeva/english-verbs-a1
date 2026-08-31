# -*- coding: utf-8 -*-
import io, json
from core import VERBS, build_rows

def fix(t):
    for m in ("+", "\u2013", "?"):
        t = t.replace('<font color="#BDBDBD" size="7"><b>%s</b></font> ' % m,
                      '<span class="mk">%s</span>' % m)
    return t


cards = []
for i, v in enumerate(VERBS):
    s, c = build_rows(i, v)
    cards.append({"n": i + 1, "v": v[0], "ru": v[3],
                  "s": fix("<br>".join(s)), "c": fix("<br>".join(c))})

DATA = json.dumps(cards, ensure_ascii=False)

HTML = """<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>200 глаголов A1 — Present Simple &amp; Present Continuous</title>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Nunito:wght@400;600;700&display=swap" rel="stylesheet">
<style>
:root{
  --ps:#1B7F3B; --pc:#7B1FA2; --prep:#D32F2F; --time:#00838F;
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
.row{display:grid;grid-template-columns:26px 104px 1fr 1fr;gap:10px;
  background:var(--card);border:1px solid var(--line);border-radius:9px;
  padding:6px 10px;margin-bottom:5px;align-items:start}
.row.done{background:var(--mint);border-color:#CFE4D8}
.row.done .verb{text-decoration:line-through;text-decoration-color:#A9C9B7}
.cb{width:16px;height:16px;accent-color:#1B7F3B;cursor:pointer;margin-top:1px}
.num{font-size:9px;color:#CBD3D6;margin-top:1px}
.verb{font-weight:700;font-size:13.5px}
.ru{font-size:10.5px;color:var(--grey);line-height:1.3}
.ex{font-size:11.5px;line-height:1.5}
.mk{color:#BDBDBD;font-weight:700;font-size:10px;margin-right:4px}
.tag{font-size:8.5px;letter-spacing:.5px;font-weight:700;display:block;
  margin-bottom:1px;text-transform:uppercase}
.tag.s{color:var(--ps)} .tag.c{color:var(--pc)}
@media(max-width:820px){
  .row{grid-template-columns:30px 1fr;gap:8px}
  .row>div.exwrap{grid-column:2}
}
</style>
</head>
<body>
<header>
  <h1>200 глаголов A1 — Present Simple &amp; Present Continuous</h1>
  <div class="sub">Отмечай галочкой глагол, который знаешь во всех шести формах</div>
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
    <b style="color:var(--prep)">предлоги</b> &nbsp;|&nbsp;
    <span style="color:var(--time)">время</span> &nbsp;&nbsp;
    <b>+</b> утверждение &nbsp; <b>–</b> отрицание &nbsp; <b>?</b> вопрос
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
    <div><div class="verb">${d.v}</div><div class="ru">${d.ru}</div></div>
    <div class="exwrap"><span class="tag s">Present Simple</span><div class="ex">${d.s}</div></div>
    <div class="exwrap"><span class="tag c">Present Continuous</span><div class="ex">${d.c}</div></div>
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
