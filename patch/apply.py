import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(a, b):
    global h
    assert h.count(a) == 1, f'{a}: {h.count(a)}'
    h = h.replace(a, b)
rep('content="37"', 'content="38"')
rep("const v=m.querySelector('.hdr').outerHTML+m.querySelector('.hdr').nextElementSibling.outerHTML;", "const v=m.querySelector('.hdr').outerHTML+m.querySelector('.hdr').nextElementSibling.outerHTML+(window.ngPlan?ngPlan(m):'');")
h = h.replace('</style>', '\n#chart select{width:100%;margin:8px 0}#chart svg{display:block;width:100%;height:auto}#top1{border:2px solid var(--ln)}\n</style>', 1)
# spread w punktach ceny, noc jako % kwoty w pozycji
rep("const costs={spreadPct:cf.sp||0,nightLong:cf.nl||0,nightShort:cf.ns||0,forcedPct:0}", "const costs={spread:cf.sp||0,spreadPct:0,nightLong:(cf.nl||0)/100*(cf.cost||0)/(cf.val||1)*cf.step,nightShort:(cf.ns||0)/100*(cf.cost||0)/(cf.val||1)*cf.step,forcedPct:0}")
rep("const cost = costs.spreadPct / 100 * entry", "const cost = (costs.spread || 0) + costs.spreadPct / 100 * entry")
rep("Wzorce.search(A,{spreadPct:ng.cf.sp||0,nightLong:ng.cf.nl||0,nightShort:ng.cf.ns||0})", "Wzorce.search(A,{spread:ng.cf.sp||0,nightLong:ngNight(ng.cf.nl),nightShort:ngNight(ng.cf.ns)})")
rep("{ spreadPct = 0, nightLong = 0, nightShort = 0 }", "{ spread = 0, spreadPct = 0, nightLong = 0, nightShort = 0 }")
rep("- spreadPct / 100 * c[a].o - (p.side", "- spread - spreadPct / 100 * c[a].o - (p.side")
rep("-f.sp*x.p/100-(x.d>0?f.nl:f.ns)*nights)", "-f.sp-ngNight(x.d>0?f.nl:f.ns)*nights)")
rep("['nl','Opłata za noc Long (pkt)'],['ns','Opłata za noc Short (pkt)']", "['nl','Opłata za noc Long (% kwoty w pozycji)'],['ns','Opłata za noc Short (% kwoty w pozycji)']")
rep("show=()=>i.value=String(ng.cf.sp).replace('.',',')+' %';", "show=()=>i.value=String(ng.cf.sp||0).replace('.',',');")
rep("i.previousElementSibling.textContent='Spread (% ceny)';", "i.previousElementSibling.textContent='Spread (przesunięcie ceny, np. 0,0020)';")
rep("['Spread','procent ceny płacony przy każdej transakcji.']", "['Spread','o tyle cena jest gorsza przy każdej transakcji, np. 0,0020.']")
rep("['Opłata za noc','koszt trzymania przez północ, w punktach ceny.']", "['Opłata za noc','procent kwoty włożonej w pozycję (kontrakty × koszt), za każdą noc.']")
a = h.index("setTimeout(()=>{if(ng.cf.pct)return;"); b = h.index("},1800);", a) + len("},1800);")
h = h[:a] + """window.ngNight=p=>(p||0)/100*(ng.cf.cost||0)/(ng.cf.val||1)*(ng.cf.step||0);
['nl','ns'].forEach(k=>{const e=q(`#cfg [data-k=${k}]`),s=()=>e.value=String(ng.cf[k]||0).replace('.',',')+' %';e.type='text';e.inputMode='decimal';e.onfocus=()=>e.value=ng.cf[k]||'';e.onblur=s;s()});
setTimeout(()=>{const f=ng.cf;if(f.v2)return;const L=db.hc.filter(c=>c.o!=null).pop(),demo=sessionStorage.getItem('ng-mode')==='demo';
if(f.pct&&f.sp&&!L)return;f.sp=demo?0.002:f.pct&&L?+(f.sp*L.c/100).toFixed(4):f.sp||0;
for(const k of['nl','ns'])f[k]=demo?0.05:f[k]&&f.cost?+(f[k]/(f.step||1)*f.val/f.cost*100).toFixed(3):0;
f.v2=1;localStorage.setItem(K+'-c',JSON.stringify(f));show();['nl','ns'].forEach(k=>q(`#cfg [data-k=${k}]`).onblur())},1800);""" + h[b:]
k = h.rindex('</script>')
h = h[:k] + r'''try{(()=>{const q=s=>document.querySelector(s),dt=t=>t.slice(0,10).split('-').reverse().join('.')+' '+t.slice(11);
// 7: plan transakcji na karcie decyzji
window.ngPlan=m=>{const badge=m.querySelector('.bdg').textContent,k=badge.includes('Long')?'L':badge.includes('Short')?'S':null;
if(!k)return'<p class="sm mu">Wejście, stop loss i take profit pojawią się, gdy warunki zostaną spełnione.</p>';
const[A,P]=ngPicks(),a=P[0][1],t=a.T.find(x=>x.o&&x.o.k===k)?.o,p=t?t.p:A.at(-1).c,d=k==='L'?1:-1,r=a.S[k],s=A.slice(-14),u=r.u==1?p/100:r.u==2?s.reduce((z,x)=>z+x.h-x.l,0)/s.length:1,sl=t?t.SL:r.sl*u,tp=t?t.TP:r.tp*u,f=v=>v.toFixed(3).replace('.',',');
return ngUI.tiles([['Kierunek',d>0?'▲ Long':'▼ Short'],[t?'Wejście':'Wejście (około)',f(p)],['Stop loss',sl?f(p-d*sl):'brak'],['Take profit',tp?f(p+d*tp):'brak'],['Kwota',badge.startsWith('NIE')?'0 zł':ngSize(a.x.v).t]])};
// 10: wykres
const c=document.createElement('div');c.className='card';c.id='chart';q('#today').prepend(c);let off=0,sel=0;
function draw(){const[A,P]=ngPicks(),S=P.filter(p=>p[1]),a=(S[sel]||S[0])[1];if(A.length<2){c.innerHTML='<b>Wykres</b><p class="mu">Brak świec z cenami.</p>';return}
off=Math.max(0,Math.min(off,A.length-60));const V=A.slice(Math.max(0,A.length-off-60),A.length-off),hi=Math.max(...V.map(x=>x.h)),lo=Math.min(...V.map(x=>x.l)),y=v=>14+(hi-v)/(hi-lo||1)*172,x=i=>4+i*5.6,at=new Map(V.map((v,i)=>[v.t,i]));
let g=V.map((v,i)=>{const col=v.c>=v.o?'var(--g)':'var(--r)';return`<line x1="${x(i)+2}" x2="${x(i)+2}" y1="${y(v.h)}" y2="${y(v.l)}" stroke="${col}"/><rect x="${x(i)}" y="${y(Math.max(v.o,v.c))}" width="4" height="${Math.max(1,Math.abs(y(v.o)-y(v.c)))}" fill="${col}"/>`}).join('');
for(const t of a.m){const i=at.get(t.t),j=at.get(t.x),L=t.k==='L';if(i!=null)g+=`<text x="${x(i)+2}" y="${L?y(V[i].l)+11:y(V[i].h)-3}" text-anchor="middle" font-size="10" fill="var(--${L?'g':'r'})">${L?'▲':'▼'}</text>`;if(j!=null)g+=`<circle cx="${x(j)+2}" cy="${y(V[j].c)}" r="3" fill="var(--card)" stroke-width="1.8" stroke="var(--${t.v>0?'g':'r'})"/>`}
const o=a.T.find(t=>t.o)?.o;if(o&&!off){const d=o.k==='L'?1:-1;for(const[v,col,n]of[[o.p,'--bl','wejście'],[o.SL&&o.p-d*o.SL,'--r','SL'],[o.TP&&o.p+d*o.TP,'--g','TP']])if(v&&v<=hi&&v>=lo)g+=`<line x1="0" x2="340" y1="${y(v)}" y2="${y(v)}" stroke="var(${col})" stroke-dasharray="4"/><text x="342" y="${y(v)+3}" font-size="9" fill="var(${col})">${n}</text>`}
const f=v=>v.toFixed(3).replace('.',',');
c.innerHTML=`<b>Wykres i transakcje</b><select aria-label="Strategia na wykresie">${S.map((p,i)=>`<option value="${i}"${i==sel?' selected':''}>${p[0]}</option>`).join('')}</select><svg viewBox="0 0 370 204" fill="currentColor" role="img" aria-label="Wykres świecowy">${g}<text x="342" y="10" font-size="9">${f(hi)}</text><text x="342" y="200" font-size="9">${f(lo)}</text></svg><p class="mu sm">${dt(V[0].t)} do ${dt(V.at(-1).t)}<br>▲ wejście Long, ▼ wejście Short, kółko to wyjście: zielone z zyskiem, czerwone ze stratą.</p><div class="bar"><button type="button" class="btn s" data-o="30">‹ Starsze</button><button type="button" class="btn s" data-o="-30">Nowsze ›</button></div>`}
c.onchange=e=>{sel=+e.target.value;draw()};c.onclick=e=>{const o=e.target.dataset.o;if(o){off+=+o;draw()}};
const go=()=>{if(q('#nav .on').dataset.t==='today')draw()};setTimeout(go,2000);q('#nav').addEventListener('click',()=>setTimeout(go,80));document.addEventListener('close',()=>setTimeout(go,80),true)})()}catch(e){console.error(e)}
''' + h[k:]
page.write_text(h, encoding='utf-8', newline='')
