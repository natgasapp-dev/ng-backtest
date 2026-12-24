import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(a, b):
    global h
    assert h.count(a) == 1, f'{a}: {h.count(a)}'
    h = h.replace(a, b)
def cut(a, b, new):
    global h
    i = h.index(a); h = h[:i] + new + h[h.index(b, i):]
rep("s('m','Znacznik',[['0','Świeca 0'],['3','Świeca 3']],c.m)", "['wszystkie','Moja strategia','Najwyższa trafność','Najwięcej zarobku','Najbezpieczniejsza','Najlepsza matematycznie','Automatyczna pod Ciebie'].map((n,i)=>s('m'+(i||''),'Znacznik: '+n,[['0','Świeca 0'],['3','Świeca 3']],c['m'+(i||'')])).join('')")
rep("['k','s','m','pe',", "['k','s','m','m1','m2','m3','m4','m5','m6','pe',")
cut("function drawB(){", "au.onchange=", """function drawB(){const[A,P]=picks(),L=A.at(-1);if(!L){ad.innerHTML='<b>Co teraz</b><p class="mu">Brak świec z cenami.</p>';return}
ad.innerHTML=`<b>Co teraz według strategii</b><p class="mu sm">Świeca ${dt(L.t)}, cena ${L.c}. To statystyka z przeszłości, nie gwarancja.</p>`+P.map(([n,a])=>{if(!a)return'';const t=a.T.find(t=>t.o)?.o,now=['L','S'].find(k=>ng.now(A,k,a.S[k])),k=t?t.k:now,d=k==='L'?1:-1,x=a.x.neu,late=t&&now!==k&&(L.c-t.p)*d>0;
const [w,c]=!k?['NIE BRAĆ','r']:late?['NIE BRAĆ','r']:a.x.v==='potwierdza się'?['BRAĆ','g']:a.x.v.startsWith('niepewna')?['OSTROŻNIE','a']:['NIE BRAĆ','r'];
return`<div class="it"><div class="hdr"><b>${n}</b><span class="bdg ${c}">${w}${k?d>0?' ▲ Long':' ▼ Short':''}</span></div><div class="sm mu">${!k?'Warunki wejścia niespełnione':late?'Ruch już częściowo za nami':a.x.v}</div>${tiles([['Trafność (nowsze)',x.n<10?'za mało danych':Math.round(x.hit*100)+'%'],['Średnio na transakcję',x.n?(x.s/x.n/L.c*100).toFixed(2)+'%':'–'],['Ile wydać',window.ngSize?ngSize(a.x.v).t:'–'],['Od '+dt(A[0].t).slice(0,10),z(a.m.reduce((s,v)=>s+v.v,0))]])}${bar(x.n<10?0:x.hit*100)}${chips(A,a.S,k||'L')}${t?`<div class="sm">Sygnał od ${dt(t.t)} po ${t.p.toFixed(3)} · stop loss ${t.SL?(t.p-d*t.SL).toFixed(3):'–'} · take profit ${t.TP?(t.p+d*t.TP).toFixed(3):'–'}</div>`:''}</div>`}).join('')}
const NM={c:r=>`${r.cn} ${r.c==1?'zielone':'czerwone'} świece`,e:r=>`cena ${r.e==1?'nad':'pod'} EMA ${r.en}`,w:r=>`%R ${r.w==1?'poniżej':'powyżej'} ${r.wn}`,b:r=>`${r.b==1?'dolna':'górna'} wstęga`,v:r=>`podświeczka ${r.v==1?'zielona':'czerwona'}`};
const chips=(A,S,k)=>`<div class="chips">${k==='L'?'Long':'Short'}: `+Object.keys(NM).filter(i=>S[k][i]).map(i=>{const ok=A&&ng.now(A,k,{...S[k],c:0,e:0,w:0,b:0,v:0,[i]:S[k][i]});return`<span class="${A?ok?'g':'r':''}">${A?ok?'✓ ':'✗ ':''}${NM[i](S[k])}</span>`}).join('')+'</div>';
const tiles=l=>`<div class="tg">${l.map(([t,v])=>`<div><small>${t}</small><b>${v}</b></div>`).join('')}</div>`,bar=p=>`<div class="br"><i style="width:${p}%"></i></div>`;
window.ngUI={chips,tiles,bar};
""")
cut("function results(){", "sec.oninput=", """function results(){const[A]=data(),z=v=>money(v)+' zł',U=window.ngUI;if(!U)return setTimeout(results,300);['L','S'].forEach(k=>{const{all:a,old:o,neu:n,v}=stat(run(A,k),A),m=Math.max(Math.abs(o.s),Math.abs(n.s))||1;
q('#sr'+k).innerHTML=`<div class="hdr"><span class="bdg ${v==='potwierdza się'?'g':v.startsWith('niepewna')?'a':'r'}">${v}</span><b class="${a.s<0?'neg':'pos'}">${z(a.s)}</b></div>${U.chips(null,st,k)}${U.tiles([['Trafność',a.n<10?'za mało danych':Math.round(a.hit*100)+'%'],['Transakcje',a.n],['Obsunięcie',z(a.dd)],['Profit factor',a.n?a.pf:'–'],['Średni zysk',z(a.aw)],['Średnia strata',z(a.al)]])}${[['Starsze dane',o],['Nowsze dane',n]].map(([t,x])=>`<div class="sm">${t}: <b>${z(x.s)}</b> (${x.n})</div><div class="br ${x.s<0?'r':''}"><i style="width:${Math.abs(x.s)/m*100}%"></i></div>`).join('')}`})}
""")
rep('<meta name="app-version" content="24">', '<meta name="app-version" content="25">')
h += '''<style>.hdr{display:flex;justify-content:space-between;align-items:center;gap:8px}.bdg{border-radius:99px;padding:4px 10px;font-weight:700;font-size:12px}.bdg.g,.chips .g{background:color-mix(in srgb,var(--g) 18%,transparent);color:var(--g)}.bdg.r,.chips .r{background:color-mix(in srgb,var(--r) 15%,transparent);color:var(--r)}.bdg.a{background:color-mix(in srgb,var(--am) 20%,transparent);color:var(--am)}
.tg{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin:8px 0}.tg>div{border:1px solid var(--ln);border-radius:12px;padding:8px}.tg small,.tg b{display:block}.tg b{color:var(--tx)}#pos>b{display:block}.tg small{color:var(--mu);font-size:11px}.br{height:8px;border-radius:8px;background:var(--ln);overflow:hidden;margin:4px 0 8px}.br i{display:block;height:100%;background:var(--g);transition:width .5s}.br.r i{background:var(--r)}
.chips{display:flex;flex-wrap:wrap;gap:6px;font-size:12px;align-items:center;margin:8px 0}.chips span{border:1px solid var(--ln);border-radius:99px;padding:3px 9px}</style>
'''
page.write_text(h, encoding='utf-8', newline='')
