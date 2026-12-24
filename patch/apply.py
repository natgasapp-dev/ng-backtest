import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(a, b):
    global h
    assert h.count(a) == 1, f'{a}: {h.count(a)}'
    h = h.replace(a, b)
rep("*cf.val*cf.qty)", "*cf.val*(cf.min||cf.qty||1))")
rep("SL=r.sl*M,", "F=cf.so&&cf.val?cf.cost*cf.so/100/cf.val*cf.step:0,SL=F?Math.min(r.sl*M||F,F):r.sl*M,")
rep("['qty','Ilość kontraktów']", "['min','Minimalna ilość kontraktów'],['cost','Koszt 1 kontraktu (zł)'],['so','Przymusowe zamknięcie przy stracie (% kosztu)']")
rep('value="${ng.cf[k]}"', 'value="${ng.cf[k]||0}"')
rep("function form(){", "function form(){return;")
rep("p=J(K+'-p',null);", "P0=J(K+'-ps',[]);")
rep("if(p){const r=", "for(const p of P0){const r=")
rep("['s','c','p'].map(k=>[k,", "['s','c','ps','pl'].map(k=>[k,")
rep("for(const k of ['s','c','p'])", "for(const k of ['s','c','ps','pl'])")
rep("(k!=='p'||(localStorage.getItem(K+'-p')||'null')==='null')", "(k!=='ps'||(localStorage.getItem(K+'-ps')||'[]')==='[]')")
rep("const why=(r,", "window.ngPicks=picks;const why=(r,")
rep('<br><span class="mu">Dlaczego:', '<br>Ile wydać: <b>${window.ngSize?ngSize(a.x.v).t:\'\'}</b><br><span class="mu">Dlaczego:')
rep("all=list().map(", "all=ngPicks()[1].filter(p=>p[1]).map(p=>[p[0],p[1].S]).map(")
rep("<b>${a.x.v}</b></small>", "<b>${ngPicks()[1].find(p=>p[0]===a.n)?.[1].x.v}</b></small>")
rep('<meta name="app-version" content="23">', '<meta name="app-version" content="24">')
h += '''<style>#npc{display:none!important}body.np #today .two>div:first-child>#pos.card{display:block!important}#pos input,#pos select{width:100%;margin:4px 0 8px}</style>
<script>(()=>{
const q=s=>document.querySelector(s),J=(k,d)=>{try{return JSON.parse(localStorage.getItem(K+k))??d}catch(_){return d}},put=(k,v)=>localStorage.setItem(K+k,JSON.stringify(v));
if(!localStorage.getItem(K+'-ps')){const o=J('-p',null);put('-ps',o?[{...o,n:'Moja strategia',q:ng.cf.min||1}]:[])}
const c=document.createElement('div');c.id='pos';c.className='card';q('#npc').before(c);let want=false,sel='Moja strategia';
const z=v=>(+v.toFixed(2))+' zł',dt=t=>new Date(t).toLocaleString('pl-PL',{dateStyle:'short',timeStyle:'short'});
window.ngSize=v=>{const f=ng.cf,part=v==='potwierdza się'?.2:v&&v.startsWith('niepewna')?.05:0,min=f.min||1;if(!part)return{n:0,t:'nie brać ('+v+')'};if(!f.cost||!f.cap)return{n:0,t:'uzupełnij portfel i koszt kontraktu'};const n=Math.floor(f.cap*part/f.cost);return n<min?{n:0,t:`nie brać: ${part*100}% portfela to mniej niż ${min} kontr.`}:{n,t:`${n} kontr. = ${z(n*f.cost)} (${part*100}% portfela)`}};
const net=(x,cur)=>{const f=ng.cf,nights=Math.round((new Date().setHours(0,0,0,0)-new Date(x.t).setHours(0,0,0,0))/864e5);return((cur-x.p)*x.d-f.sp*x.p/100-(x.d>0?f.nl:f.ns)*nights)/(f.step||1)*f.val*x.q};
function draw(){const P=J('-ps',[]),f=ng.cf,L=ng.data()[0].at(-1),cur=L?L.c:null,used=P.reduce((s,x)=>s+x.q*(f.cost||0),0);
document.body.classList.toggle('np',!P.length&&!want);
let h=`<b>Portfel</b><label>Masz pieniędzy (zł)</label><input type="number" min="0" data-cap value="${f.cap||0}"><p class="sm">Wolne: <b>${z((f.cap||0)+J('-pl',0)-used)}</b> · w pozycjach ${z(used)}</p>`;
h+=P.length?P.map((x,i)=>{const v=cur==null?0:net(x,cur),stop=f.so&&f.val?x.p-x.d*f.cost*f.so/100/f.val*f.step:null;return`<div class="it"><b class="${x.d>0?'pos':'neg'}">${x.d>0?'▲ Long':'▼ Short'}</b> · ${x.n}<br><span class="sm">od ${dt(x.t)} po ${x.p} · ${x.q} kontr.${stop?' · zamknięcie przymusowe '+stop.toFixed(3):''}</span><br><b class="${v<0?'neg':'pos'}">${z(v)}</b> <button type="button" class="btn s" data-end="${i}">Zamknij</button></div>`}).join(''):'<p><b>Brak otwartej pozycji</b></p>';
if(want){const S=ngPicks()[1].filter(p=>p[1]),a=S.find(p=>p[0]===sel)||S[0],s=ngSize(a[1].x.v);h+=`<label>Strategia</label><select data-st>${S.map(p=>`<option${p[0]===a[0]?' selected':''}>${p[0]}</option>`).join('')}</select><p class="sm">Cena ze świecy: <b>${cur??'brak'}</b><br>Sugestia: <b>${s.t}</b></p><label>Kontrakty</label><input type="number" min="1" data-q value="${s.n||f.min||1}"><div class="bar"><button type="button" class="btn" data-d="1">▲ Long</button><button type="button" class="btn s" data-d="-1">▼ Short</button></div>`}
else h+=`<div class="bar"><button type="button" class="btn" data-new>Utwórz pozycję</button></div>`;c.innerHTML=h}
c.onchange=e=>{const t=e.target;if('cap'in t.dataset){ng.cf.cap=+t.value||0;put('-c',ng.cf);draw()}if('st'in t.dataset){sel=t.value;draw()}};
c.onclick=e=>{const d=e.target.dataset,P=J('-ps',[]),L=ng.data()[0].at(-1);if('new'in d){want=true}else if(d.d){const n=+c.querySelector('[data-q]').value;if(!L)return toast('Najpierw wpisz cenę w świecy (···).');if(!(n>=(ng.cf.min||1)))return toast('Minimum '+(ng.cf.min||1)+' kontr.');P.push({d:+d.d,p:L.c,t:Date.now(),n:sel,q:n});put('-ps',P);want=false}else if(d.end){const x=P.splice(+d.end,1)[0];if(L)put('-pl',J('-pl',0)+net(x,L.c));put('-ps',P)}else return;draw()};
setTimeout(draw,1900);q('#nav').addEventListener('click',()=>setTimeout(draw,60));document.addEventListener('close',()=>setTimeout(draw,60),true);
})();</script>
'''
page.write_text(h, encoding='utf-8', newline='')
