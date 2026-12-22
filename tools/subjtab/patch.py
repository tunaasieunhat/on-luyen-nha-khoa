# Tab "Chuyên ngành / Chuyên ngành khác" + ô tìm kiếm môn học cho mọi danh sách chọn môn
# (Ôn tập lý thuyết #th-subjects, Câu hỏi hệ thống #sys-subjects, Phòng thi #ex-subjects, OSCE .os-row, Flashcard #deck-filter -> nhóm optgroup).
#   python3 -I tools/subjtab/patch.py check|patch      (chạy lại nhiều lần vẫn ra cùng kết quả)
import os, sys, re
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../..')
FILES = ['index.html', 'source/on-luyen-nha-khoa-offline.html', 'android/app/src/main/assets/www/index.html']
CN = ['Vật liệu nha khoa', 'Bệnh học miệng - Hàm mặt 2', 'Cắn khớp học', 'Giải phẫu răng', 'Sinh học miệng', 'Mô Phôi Răng Miệng', 'Mô Phỏng Nha Khoa', 'Phẫu thuật thực hành RHM']
CSS = r'''<style>/* @@SJT-CSS */
.sjbar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 0 10px}
.sjbar .sj-q{flex:1 1 220px;min-width:0;position:relative}
.sjbar .sj-q input{width:100%;padding-left:38px}
.sjbar .sj-q svg{position:absolute;left:12px;top:50%;transform:translateY(-50%);width:18px;height:18px;stroke:var(--muted,#667);fill:none;stroke-width:2;pointer-events:none}
.sjbar .sj-tabs{display:grid;grid-template-columns:1fr 1fr;gap:6px;flex:1 1 100%}
.sjbar .sj-tab{width:100%;min-width:0;display:inline-flex;align-items:center;justify-content:center;white-space:nowrap;font-size:.82rem;padding:7px 6px}
.sjbar .sj-tab b{margin-left:6px;font-size:.78em;padding:1px 7px;border-radius:999px;background:var(--line,#dde);color:var(--ink,#123)}
.sjbar .sj-tab[aria-pressed="true"] b{background:var(--ink,#123);color:#fff}
.sjbar.sj-searching .sj-tabs{opacity:.45}
.sj-hide{display:none!important}
.sj-empty{grid-column:1/-1;margin:2px 0 4px;color:var(--muted,#667);font-size:.92rem}
</style>'''
JS = r'''<script>/* @@SJT-JS */(function(){
var CN=__CN__;
function norm(s){return String(s||'').normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[đĐ]/g,'d').toLowerCase().replace(/[^a-z0-9]+/g,' ').trim()}
var CNN=CN.map(norm);
function isCN(n){return CNN.indexOf(norm(n))>=0}
function acr(n){return norm(n).split(' ').map(function(w){return w[0]||''}).join('')}
function match(n,q){var a=norm(n),b=norm(q);if(!b)return true;return a.indexOf(b)>=0||acr(n).indexOf(b.replace(/ /g,''))===0}
var TAB='cn';try{TAB=localStorage.getItem('sj-tab')||'cn'}catch(e){}
var Q={},BOXES=[];
function nameOf(b){var s=b.querySelector('strong');return ((s?s.textContent:b.textContent)||'').trim()}
function items(box){return Array.prototype.filter.call(box.children,function(c){return c.tagName==='BUTTON'})}
var ICON='<svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>';
function bar(box,id){
  var p=box.previousElementSibling;if(p&&p.classList&&p.classList.contains('sjbar'))return p;
  var d=document.createElement('div');d.className='sjbar';d.setAttribute('data-sjfor',id);
  d.innerHTML='<label class="sj-q">'+ICON+'<input class="input" type="search" placeholder="Tìm môn học…" aria-label="Tìm môn học" autocomplete="off"></label>'+
    '<div class="sj-tabs" role="tablist"><button class="chip sj-tab" type="button" data-sjtab="cn">Chuyên ngành<b>0</b></button><button class="chip sj-tab" type="button" data-sjtab="khac">Chuyên ngành khác<b>0</b></button></div>';
  box.parentNode.insertBefore(d,box);
  d.querySelector('input').addEventListener('input',function(e){Q[id]=e.target.value;apply(box,id)});
  d.addEventListener('click',function(e){var t=e.target.closest('[data-sjtab]');if(!t)return;TAB=t.getAttribute('data-sjtab');try{localStorage.setItem('sj-tab',TAB)}catch(_){}
    var inp=d.querySelector('input');if(inp.value){inp.value='';Q[id]='';}
    BOXES.forEach(function(x){apply(x.box,x.id)})});
  // lần đầu: nếu môn đang chọn nằm ở tab kia thì mở tab đó
  var sel=items(box).filter(function(b){return b.getAttribute('aria-pressed')==='true'})[0];
  if(sel){var c=isCN(nameOf(sel))?'cn':'khac';if(c!==TAB)TAB=c}
  return d;
}
function apply(box,id){
  var d=bar(box,id),q=Q[id]||'',its=items(box),n={cn:0,khac:0},shown=0;
  its.forEach(function(b){var nm=nameOf(b),c=isCN(nm)?'cn':'khac';n[c]++;var ok=q?match(nm,q):c===TAB;b.classList.toggle('sj-hide',!ok);if(ok)shown++});
  d.classList.toggle('sj-searching',!!q);
  Array.prototype.forEach.call(d.querySelectorAll('[data-sjtab]'),function(t){var k=t.getAttribute('data-sjtab');t.setAttribute('aria-pressed',String(!q&&k===TAB));t.querySelector('b').textContent=n[k]});
  var em=box.querySelector('.sj-empty');
  if(!shown&&its.length){if(!em){em=document.createElement('p');em.className='sj-empty';box.appendChild(em)}em.textContent=q?'Không tìm thấy môn nào khớp "'+q+'".':'Chưa có môn nào trong nhóm này.'}
  else if(em)em.remove();
}
function watch(box,id){
  if(!box||box.__sj)return;box.__sj=1;BOXES.push({box:box,id:id});
  new MutationObserver(function(r){if(r.some(function(x){return Array.prototype.some.call(x.addedNodes,function(nd){return nd.tagName==='BUTTON'})}))apply(box,id)}).observe(box,{childList:true});
  if(items(box).length)apply(box,id);
}
function group(sel){
  if(!sel||sel.__sjg)return;sel.__sjg=1;
  function run(){
    if(sel.querySelector('optgroup'))return;
    var v=sel.value,ops=Array.prototype.slice.call(sel.options);if(ops.length<3)return;
    var g1=document.createElement('optgroup'),g2=document.createElement('optgroup');g1.label='Chuyên ngành';g2.label='Chuyên ngành khác';
    ops.forEach(function(o){if(o.value==='all')return;var nm=o.textContent.replace(/\s*\(\d+\)\s*$/,'');(isCN(nm)?g1:g2).appendChild(o)});
    if(g1.children.length)sel.appendChild(g1);if(g2.children.length)sel.appendChild(g2);sel.value=v;
  }
  new MutationObserver(run).observe(sel,{childList:true});run();
}
function scan(){
  watch(document.getElementById('th-subjects'),'th');watch(document.getElementById('sys-subjects'),'sys');watch(document.getElementById('ex-subjects'),'ex');
  Array.prototype.forEach.call(document.querySelectorAll('.os-row'),function(r){if(r.querySelector('[data-ossub]'))watch(r,'os')});
  group(document.getElementById('deck-filter'));
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',scan);else scan();
new MutationObserver(function(r){for(var i=0;i<r.length;i++)for(var j=0;j<r[i].addedNodes.length;j++){var nd=r[i].addedNodes[j];if(nd.nodeType===1&&(nd.classList.contains('os-row')||(nd.querySelector&&nd.querySelector('.os-row')))){scan();return}}}).observe(document.documentElement,{childList:true,subtree:true});
window.__sjt={isCN:isCN,match:match};
})();</script>'''
import json
BLOCK = CSS + '\n' + JS.replace('__CN__', json.dumps(CN, ensure_ascii=False))
mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
for f in FILES:
    p = f'{R}/{f}'; h = open(p, encoding='utf8').read(); n0 = len(h)
    h = re.sub(r'<style>/\* @@SJT-CSS \*/.*?</style>\n<script>/\* @@SJT-JS \*/.*?</script>', '', h, flags=re.S)
    i = h.rfind('</body>')
    h = (h[:i] + BLOCK + '\n' + h[i:]) if i > 0 else (h.rstrip('\n') + '\n' + BLOCK + '\n')
    print(f, n0, '->', len(h))
    if mode == 'patch': open(p, 'w', encoding='utf8').write(h)
