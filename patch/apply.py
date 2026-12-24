import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(old, new):
    global h
    assert h.count(old) == 1, f'{old}: {h.count(old)}'
    h = h.replace(old, new)
rep("function run1(A,k,S){", "function atr(A,i){const s=A.slice(Math.max(0,i-13),i+1);return s.reduce((a,x)=>a+x.h-x.l,0)/s.length}\nfunction run1(A,k,S){")
rep("const p=A[i].c;", "const p=A[i].c,M=r.u==1?p/100:r.u==2?atr(A,i):1,SL=r.sl*M,TP=r.tp*M;")
rep("if(r.sl&&(d>0?x.l<=p-r.sl:x.h>=p+r.sl))v=-r.sl;else if(r.tp&&(d>0?x.h>=p+r.tp:x.l<=p-r.tp))v=r.tp;", "if(SL&&(d>0?x.l<=p-SL:x.h>=p+SL))v=-SL;else if(TP&&(d>0?x.h>=p+TP:x.l<=p-TP))v=TP;")
rep("i=j;break}}}return T}", "i=j;break}if(j==A.length-1){T.o={k,p,t:A[i].t,SL,TP};i=j}}}return T}")
rep("T.m.push(...(r.m||[]));", "T.m.push(...(r.m||[]));T.o=r.o;")
rep("const why=r.tp&&d>=r.tp?'take profit':r.sl&&d<=-r.sl?", "const M=r.u==1?pos.p/100:r.u==2?atr(B0,B0.length-1):1,why=r.tp&&d>=r.tp*M?'take profit':r.sl&&d<=-r.sl*M?")
rep("${sel(k,'o',", "${sel(k,'u','TP i SL liczone jako',['punkty ceny','procent ceny','bezpieczny (× zasięg świecy)'])}${sel(k,'o',")
rep("stat:(T,A)=>stat(T,A)}", "stat:(T,A)=>stat(T,A),now:(A,k,r)=>sig(A,ema(A,r.en),A.length-1,r)}")
rep('<meta name="app-version" content="19">', '<meta name="app-version" content="20">')
h += '''<style>#str#str>#auto{display:block!important}#auto input,#auto select{width:100%;margin:4px 0 8px}.it{padding:10px 0;border-top:1px solid var(--ln)}</style>
<script>(()=>{
const q=s=>document.querySelector(s),B={c:0,cn:2,e:0,en:20,w:0,wn:-80,b:0,bn:20,v:0,x:6,tp:0,sl:0,o:0,u:2};
const C=[];for(const[l,s]of[[{c:1},{c:2}],[{c:1,e:1},{c:2,e:2}],[{e:1,en:50},{e:2,en:50}],[{c:1,cn:3},{c:2,cn:3}],[{w:1},{w:2,wn:-20}],[{b:1},{b:2}]])for(const x of[3,6,12])for(const tp of[0,2,4])for(const sl of[0,2,4])C.push({L:{...B,...l,x,tp,sl},S:{...B,...s,x,tp,sl}});
let o;try{o=JSON.parse(localStorage.getItem(K+'-a'))}catch(_){}o=o||{g:2,hit:0,dd:0,min:0};
const z=v=>(v>0?'+':'')+ng.money(v)+' zł',dt=t=>t.slice(0,10).split('-').reverse().join('.')+' '+t.slice(11);
const ev=(A,S)=>{const T=['L','S'].map(k=>ng.run(A,k,S)),m=T.flatMap(t=>t.m||[]);return{S,T,m,x:ng.stat({m},A)}};
let key='',all=[];
function picks(){const[A]=ng.data(),k=A.length+(A.at(-1)?.t||'')+JSON.stringify(ng.cf);if(k!==key){key=k;all=C.map(S=>ev(A,S))}
const ok=all.filter(a=>a.x.old.n>=20),top=(f,l=ok)=>[...l].sort((a,b)=>f(b)-f(a))[0],safe=a=>a.x.old.s>0?a.x.old.s/(a.x.old.dd||1e-9):a.x.old.s-1e9;
const mine=ok.filter(a=>(!o.hit||a.x.old.hit*100>=o.hit)&&(!o.dd||ng.money(a.x.old.dd)<=o.dd)&&(!o.min||ng.money(a.x.old.s)>=o.min));
return[A,[['Moja strategia',ev(A,ng.st)],['Najwyższa trafność',top(a=>a.x.old.hit)],['Najwięcej zarobku',top(a=>a.x.old.s)],['Najbezpieczniejsza',top(safe)],['Najlepsza matematycznie',top(a=>a.x.old.t)],['Automatyczna pod Ciebie',top([a=>a.x.old.s,safe,a=>a.x.old.t][o.g],mine)]]]}
const why=(r,u=['pkt','%','× zasięg'][r.u||0])=>[r.c&&`${r.cn} ${r.c==1?'zielone':'czerwone'} świece`,r.e&&`cena ${r.e==1?'nad':'pod'} EMA ${r.en}`,r.w&&`%R ${r.w==1?'poniżej':'powyżej'} ${r.wn}`,r.b&&`dotknięcie ${r.b==1?'dolnej':'górnej'} wstęgi`,r.v&&`podświeczka ${r.v==1?'zielona':'czerwona'}`].filter(Boolean).join(', ')+`; wyjście po świecach: ${r.x||'–'}, TP ${r.tp||'–'}, SL ${r.sl||'–'} (${u})`;
const au=document.createElement('div');au.id='auto';au.className='card';q('#str').append(au);
const ad=document.createElement('div');ad.id='adv';ad.className='card';q('#today').append(ad);
const inp=(k,t)=>`<label>${t}</label><input type="number" min="0" data-k="${k}" value="${o[k]}">`;
function drawA(){const[A,P]=picks(),end=Date.parse(A.at(-1)?.t||0);
au.innerHTML=`<b>Strategie automatyczne</b><p class="mu sm">Dobierane na starszych 70% danych, sprawdzane na nowszych.</p><label>Czego chcesz</label><select data-k="g">${['Zarobić dużo','Bezpieczniej','Pośrednio'].map((n,i)=>`<option value="${i}"${o.g==i?' selected':''}>${n}</option>`).join('')}</select>${inp('hit','Minimalna trafność % (0 = dowolna)')}${inp('dd','Największe obsunięcie zł (0 = dowolne)')}${inp('min','Minimalny zysk zł (0 = dowolny)')}`+
P.slice(1).map(([n,a])=>a?`<div class="it"><b>${n}</b><div class="mu sm">${why(a.S.L)} (Short odwrotnie)</div><div class="sm">Trafność ${Math.round(a.x.all.hit*100)}% · obsunięcie ${ng.money(a.x.all.dd)} zł · ${a.x.v}<br>${[['1 dzień',1],['7 dni',7],['30 dni',30],['całość',1e5]].map(([t,d])=>t+' '+z(a.m.filter(v=>Date.parse(v.t)>end-d*864e5).reduce((s,v)=>s+v.v,0))).join(' · ')}</div></div>`:`<div class="it"><b>${n}</b><div class="mu sm">Żadna nie spełnia warunków albo za mało danych.</div></div>`).join('')}
function drawB(){const[A,P]=picks(),L=A.at(-1);if(!L){ad.innerHTML='<b>Co teraz</b><p class="mu">Brak świec z cenami.</p>';return}
ad.innerHTML=`<b>Co teraz według strategii</b><p class="mu sm">Ostatnia świeca: ${dt(L.t)}, cena ${L.c}</p>`+P.map(([n,a])=>{if(!a)return'';const t=a.T.find(t=>t.o)?.o,now=['L','S'].find(k=>ng.now(A,k,a.S[k])),k=t?t.k:now,d=k==='L'?1:-1,side=d>0?'<b class="pos">▲ Long</b>':'<b class="neg">▼ Short</b>';
let s='Bez pozycji: warunki niespełnione.';
if(k){const move=t?(L.c-t.p)*d:0,lv=v=>v.toFixed(3);s=(t?`Otwarta ${side} od ${dt(t.t)} po ${lv(t.p)} · od wejścia ${z(move-ng.cf.sp)}`:`Otwórz teraz ${side}`)+(t&&(t.SL||t.TP)?`<br>Stop loss ${t.SL?lv(t.p-d*t.SL):'–'} · take profit ${t.TP?lv(t.p+d*t.TP):'–'}`:'')+`<br>Wejść teraz? <b>${a.x.v!=='potwierdza się'?'Ostrożnie: '+a.x.v:!t||move<=0||now===k?'Tak':'Nie, część ruchu już za nami'}</b><br><span class="mu">Dlaczego: ${why(a.S[k])}</span>`}
return`<div class="it sm"><b>${n}</b><br>${s}<br>Od ${dt(A[0].t).slice(0,10)} dałaby ${z(a.m.reduce((s,v)=>s+v.v,0))} (${a.m.length} transakcji)</div>`}).join('')}
au.onchange=e=>{o[e.target.dataset.k]=Number(e.target.value)||0;localStorage.setItem(K+'-a',JSON.stringify(o));drawA()};
const go=()=>{const t=q('#nav .on').dataset.t;if(t==='str')drawA();if(t==='today')drawB()};
setTimeout(go,1700);q('#nav').addEventListener('click',()=>setTimeout(go,60));
})();</script>
'''
page.write_text(h, encoding='utf-8', newline='')
