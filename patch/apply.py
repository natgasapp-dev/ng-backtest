import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(old, new):
    global h
    assert h.count(old) == 1, f'{old}: {h.count(old)}'
    h = h.replace(old, new)
rep("return{o,c:p,", "return{t:x.t,o,c:p,")
rep("function run(A,k){const r=st[k],o=st[k==='L'?'S':'L'],", "function run(A,k,S=st){const r=S[k],o=S[k==='L'?'S':'L'],")
rep("T.push(v);i=j;", "T.push(v);(T.m=T.m||[]).push({t:A[i].t,v,k});i=j;")
rep("const sec=document.createElement('div');sec.id='stx';", "window.ng={data,run,st};const sec=document.createElement('div');sec.id='stx';")
rep('<meta name="app-version" content="14">', '<meta name="app-version" content="15">')
h += '''<style>#hist#hist>#tab4{display:flex!important;gap:8px}#hist#hist.kal>#k4{display:block!important}#hist#hist.kal>.hcc{display:none!important}
#k4 select{width:100%;margin:10px 0}#k4 .mg{display:grid;grid-template-columns:repeat(7,1fr);gap:4px;text-align:center}#k4 .mg button{min-height:46px;border:1px solid var(--ln);border-radius:8px;background:transparent;color:var(--tx);font-size:11px;padding:0}
#k4 .rw{display:flex;justify-content:space-between;padding:6px 0;border-bottom:1px solid var(--ln)}</style>
<script>(()=>{
const q=s=>document.querySelector(s),hist=q('#hist'),B={c:0,cn:2,e:0,en:20,w:0,wn:-80,b:0,bn:20,v:0,x:6,tp:0,sl:0,o:0},P=(l,s)=>({L:{...B,...l},S:{...B,...s}});
const list=()=>[['Moja strategia',ng.st],['Trend EMA 50',P({e:1,en:50},{e:2,en:50})],['Odwrócenie %R',P({w:1},{w:2,wn:-20})],['Odbicie od wstęg',P({b:1},{b:2})],['Trzy świece',P({c:1,cn:3},{c:2,cn:3})]];
const tab=document.createElement('div');tab.id='tab4';tab.innerHTML='<button type="button" class="btn" data-v="">Świece</button><button type="button" class="btn s" data-v="k">Kalendarz</button>';
const card=document.createElement('div');card.id='k4';card.className='card';hist.prepend(tab,card);
const m=new Date();m.setDate(1);let sel=0,day='';
const f=v=>(v>0?'+':'')+(+v.toFixed(3)),cl=v=>v<0?'neg':'pos';
function draw(){const[A,u]=ng.data(),all=list().map(([n,S])=>{const T=['L','S'].flatMap(k=>ng.run(A,k,S).m||[]);return{n,T,s:T.reduce((a,x)=>a+x.v,0),w:T.filter(x=>x.v>0).length}});
const T=all[sel].T,y=m.getFullYear(),mo=m.getMonth(),key=d=>y+'-'+String(mo+1).padStart(2,'0')+'-'+String(d).padStart(2,'0'),pl=d=>d.split('-').reverse().join('.');
let g=['Pn','Wt','Śr','Cz','Pt','So','Nd'].map(x=>`<small>${x}</small>`).join('')+'<span></span>'.repeat((m.getDay()+6)%7);
for(let d=1;d<=new Date(y,mo+1,0).getDate();d++){const t=T.filter(x=>x.t.startsWith(key(d))),s=t.reduce((a,x)=>a+x.v,0);g+=`<button type="button" data-d="${key(d)}">${d}<br>${t.length?`<b class="${cl(s)}">${f(s)}</b>`:''}</button>`}
card.innerHTML=`<b>Kalendarz transakcji (${u})</b><select>${all.map((a,i)=>`<option value="${i}"${i==sel?' selected':''}>${a.n}</option>`).join('')}</select><div class="bar"><button type="button" class="btn s" data-m="-1">‹</button><b>${pl(key(1)).slice(3)}</b><button type="button" class="btn s" data-m="1">›</button></div><div class="mg">${g}</div>`+
(day?`<p><b>${pl(day)}</b></p>`+(T.filter(x=>x.t.startsWith(day)).sort((a,b)=>a.t<b.t?-1:1).map(x=>`<div class="rw"><span>${x.t.slice(11)} <span class="${x.k==='L'?'pos':'neg'}">${x.k==='L'?'▲ Long':'▼ Short'}</span></span><b class="${cl(x.v)}">${f(x.v)}</b></div>`).join('')||'<p class="mu">Brak transakcji.</p>'):'')+
'<p><b>Porównanie strategii</b></p>'+[...all].sort((a,b)=>b.s-a.s).map(a=>`<div class="rw"><span>${a.n}<br><small class="mu">${a.T.length} transakcji · ${a.T.length<10?'za mało danych':Math.round(a.w/a.T.length*100)+'%'}</small></span><b class="${cl(a.s)}">${f(a.s)}</b></div>`).join('')}
card.onchange=e=>{sel=+e.target.value;draw()};
card.onclick=e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.m)m.setMonth(m.getMonth()+ +b.dataset.m);else day=b.dataset.d;draw()};
tab.onclick=e=>{const v=e.target.dataset.v;if(v==null)return;hist.classList.toggle('kal',v==='k');[...tab.children].forEach(b=>b.className='btn'+(b===e.target?'':' s'));if(v)draw()};
const dm=q('#dm'),add=(t,fn)=>{const b=document.createElement('button');b.type='button';b.className='btn s';b.textContent=t;b.onclick=fn;dm.parentNode.append(b)};
const file=document.createElement('input');file.type='file';file.accept='.json';file.hidden=true;dm.parentNode.append(file);
add('Eksportuj strategię',()=>{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(ng.st)],{type:'application/json'}));a.download='ng-strategia.json';a.click()});
add('Importuj strategię',()=>file.click());
file.onchange=async()=>{try{const s=JSON.parse(await file.files[0].text());if(!s.L||!s.S)throw 0;localStorage.setItem(K+'-s',JSON.stringify({L:{...B,...s.L},S:{...B,...s.S}}));location.reload()}catch(_){toast('To nie jest plik strategii.')}};
})();</script>
'''
page.write_text(h, encoding='utf-8', newline='')
