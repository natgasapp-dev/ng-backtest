import pathlib, shutil
P = pathlib.Path
h = P('index.html').read_text(encoding='utf-8')
def rep(a, b):
    global h
    assert h.count(a) == 1, f'{a}: {h.count(a)}'
    h = h.replace(a, b)
rep('content="30"', 'content="31"')
rep("['Moja','Automatyczne','Symulacja']", "['Moja','Automatyczne','Symulacja','Wzorce']")
# 8: oba kierunki i transakcja, ktorej nie wzieto
rep("${chips(A,a.S,k||'L')}", "${k?chips(A,a.S,k):'<div class=\"sm mu\">Aby otworzyć, musi się spełnić:</div>'+chips(A,a.S,'L')+chips(A,a.S,'S')}")
rep('<div class="sm">Sygnał od ', '<div class="sm">${(JSON.parse(localStorage.getItem(K+\'-ps\'))||[]).some(p=>p.n===n)?\'\':\'<b>Trwa transakcja, której nie wziąłeś.</b><br>\'}Sygnał od ')
h = h.replace('</style>', '''
#str#str[data-v="3"]>#wz,#str#str[data-v="2"]>#sima{display:block!important}#str#str[data-v="3"]>:is(#stx,#auto,#sim){display:none!important}#sseg .btn{padding:0 9px;font-size:13px}
.qm{width:22px;height:22px;border-radius:50%;border:1px solid var(--ln);background:transparent;color:var(--bl);font-weight:700;margin-left:6px;padding:0}#qhelp{border:0;border-radius:20px;background:var(--card);color:var(--tx);width:min(340px,90vw)}#sima select{width:100%;margin:6px 0}
</style>''', 1)
lib = (P('nowa/silnik.js').read_text(encoding='utf-8') + P('nowa/wzorce.js').read_text(encoding='utf-8')).replace("NG.segments(candles, NG.weekend)", "NG.segments(candles, isClosed)").replace("`, bez: ${", "`, po drodze bez: ${")
js = r'''try{(()=>{
const q=s=>document.querySelector(s),card=id=>{const d=document.createElement('div');d.id=id;d.className='card';q('#str').append(d);return d},demo=sessionStorage.getItem('ng-mode')==='demo';
const w=card('wz'),btn=(t,k)=>`<button type="button" class="btn${k==='m'?'':' s'}" data-w="${k}">${t}</button>`;
w.innerHTML='<b>Wzorce</b><p class="mu sm">Sekwencje zdarzeń, także z warunkiem „coś się nie wydarzyło”. Szukane na starszych 60% świec, sprawdzane na nowszych.</p><div class="bar">'+btn('Szukaj w moich danych','m')+(demo?btn('Losuj z ukrytym wzorcem','h')+btn('Losuj czysty przypadek','r'):'')+'</div><div id="wzr"></div>';
function find(A,secret){const out=q('#wzr');if(A.length<500){out.innerHTML=`<p class="mu">Potrzeba co najmniej 500 świec z cenami (masz ${A.length}).</p>`;return}
const r=Wzorce.search(A,{spreadPct:ng.cf.sp||0}),L=NG.segments(A,isClosed).at(-1),E=Wzorce.events(L),n=L.length;
out.innerHTML=`<p class="sm">Sprawdzono ${r.tested} kombinacji.</p>`+(r.found.map(f=>{const p=f.p,now=Wzorce.signals(E,p,n).at(-1)===n-1;let done=0;for(let k=1;k<p.steps.length;k++)if(Wzorce.signals(E,{...p,steps:p.steps.slice(0,k)},n).at(-1)>=n-p.gap)done=k;const ok=f.verdict==='potwierdza się';
return`<div class="it"><div class="hdr"><b>${p.side>0?'▲ Long':'▼ Short'}</b><span class="bdg ${now?ok?'g':'a':'r'}">${now?ok?'BRAĆ':'OSTROŻNIE':'NIE BRAĆ'}</span></div><div class="sm">${f.text}</div><div class="sm mu">${f.verdict} · nowsze: ${f.test.n} transakcji, trafność ${Math.round(f.test.winRate*100)}% · wyjście po ${p.bars} świecach</div>${now?'':`<div class="sm">Czekamy na: <b>${E[p.steps[done]].name}</b></div>`}</div>`}).join('')||'<p>Nie znaleziono wzorca, który się sprawdza.</p>')+(secret?`<details><summary>Pokaż, co było ukryte</summary>${secret}</details>`:'')}
w.onclick=e=>{const k=e.target.dataset.w;if(!k)return;q('#wzr').textContent='Liczę…';setTimeout(()=>{if(k==='m')find(ng.data()[0]);else{const s=Wzorce.sample(Date.now(),k==='h');find(s.candles,s.secret)}},50)};
const sa=card('sima');let so=0,plus=false;
function all(){const f=ng.cf;if(!f.cost||!f.cap){sa.innerHTML='<b>Wszystkie strategie naraz</b><p class="mu">Uzupełnij portfel i koszt kontraktu.</p>';return}
const k={step:f.step,value:f.val,minContracts:f.min||1,contractCost:f.cost},stop=f.so?f.cost*f.so/100/f.val*f.step:1e9;
const R=ngPicks()[1].filter(p=>p[1]).map(([n,a])=>{const t=[...a.m].sort((x,y)=>x.t<y.t?-1:1).map(x=>({points:Math.max(x.v,-stop)})),s=re=>NG.simulate(t,{capital:f.cap,reinvest:re},k);return{n,a:s(true),b:s(false)}}).filter(r=>r.a&&(!plus||Math.max(r.a.net,r.b.net)>0)).sort((x,y)=>[y.a.net-x.a.net,y.b.net-x.b.net,x.b.ownMax-y.b.ownMax][so]);
const z=v=>Math.round(v).toLocaleString('pl-PL')+' zł';
sa.innerHTML=`<b>Wszystkie strategie naraz</b><select data-so>${['Sortuj: reinwestowanie','Sortuj: stała kwota','Sortuj: najmniej z kieszeni'].map((t,i)=>`<option value="${i}"${i==so?' selected':''}>${t}</option>`).join('')}</select><label><input type="checkbox" data-pl${plus?' checked':''}> tylko na plusie</label>`+R.map(r=>`<div class="it sm"><b>${r.n}</b><br>Reinwestowanie: <b class="${r.a.net<0?'neg':'pos'}">${z(r.a.net)}</b> · stała kwota: <b class="${r.b.net<0?'neg':'pos'}">${z(r.b.net)}</b><br>Z kieszeni maks.: ${z(r.b.ownMax)}</div>`).join('')}
sa.onchange=e=>{if('so'in e.target.dataset)so=+e.target.value;else plus=e.target.checked;all()};
document.addEventListener('click',e=>{if(e.target.closest('#sseg,#nav'))setTimeout(()=>{if(q('#str').dataset.v==='2'&&!q('#str').hidden)all()},60)});
const H={'Spread':'Różnica między ceną kupna i sprzedaży, koszt każdej transakcji.','Opłata za noc':'Koszt trzymania pozycji przez północ.','Trafność':'Odsetek transakcji zakończonych zyskiem.','bsunięcie':'Największy spadek od szczytu zysków do dołka.','Profit factor':'Suma zysków podzielona przez sumę strat. Powyżej 1 zarabia.','EMA':'Średnia cen, w której nowsze świece ważą więcej.','%R':'Miejsce ceny w zakresie z 14 świec: −100 to dno, 0 to szczyt.','stęg':'Pasmo wokół średniej, szersze przy większych wahaniach.','Take profit':'Cena, przy której zysk zamyka się sam.','Stop loss':'Cena, przy której strata zamyka pozycję.','odświeczka':'Mały znacznik pod świecą (wolumen).','Średni zysk':'Przeciętny zysk z udanej transakcji.','Średnia strata':'Przeciętna strata z nieudanej transakcji.','Nowsze':'Ostatnie 30% historii, sprawdzian strategii.','Starsze':'Pierwsze 70% historii, na nich strategia jest wybierana.','Ile wydać':'Sugerowana wielkość pozycji według oceny i portfela.','Dopłaty':'Ile trzeba dołożyć po stratach.'};
const G={'EMA':[['M0 62L200 30','EMA']],'stęg':[['M0 14L200 8','górna wstęga'],['M0 80L200 74','dolna wstęga']],'Take profit':[['M0 14L200 14','take profit']],'Stop loss':[['M0 78L200 78','stop loss']],'bsunięcie':[['M90 20L90 52','obsunięcie']]};
const d=document.createElement('dialog');d.id='qhelp';document.body.append(d);d.onclick=()=>d.close();
const show=k=>{d.innerHTML=`<b>${k==='bsunięcie'?'Obsunięcie':k==='stęg'?'Wstęgi':k==='odświeczka'?'Podświeczka':k}</b><p>${H[k]}</p>`+(G[k]?`<svg viewBox="0 0 200 90" width="100%" fill="none" stroke="currentColor" stroke-width="2"><path d="M0 70L30 40L60 55L90 20L120 52L150 30L200 36"/>${G[k].map(([p,t])=>`<path d="${p}" stroke="#0a84ff" stroke-dasharray="4"/><text x="${p.startsWith('M90')?96:4}" y="${+p.split(/[ L]/)[1]-3}" font-size="9" fill="#0a84ff" stroke="none">${t}</text>`).join('')}</svg>`:'')+'<p class="mu sm">Dotknij, aby zamknąć.</p>';d.showModal()};
const add=()=>document.querySelectorAll('main label,main .tg small,main summary').forEach(e=>{if(e.querySelector('.qm'))return;const k=Object.keys(H).find(k=>e.textContent.includes(k));if(!k)return;const b=document.createElement('button');b.type='button';b.className='qm';b.textContent='?';b.ariaLabel='Co to znaczy';b.onclick=ev=>{ev.preventDefault();ev.stopPropagation();show(k)};e.append(b)});
new MutationObserver(add).observe(q('main'),{childList:true,subtree:true});add();
})()}catch(e){console.error(e)}
'''
i = h.rindex('</script>')
h = h[:i] + lib + js + h[i:]
P('index.html').write_text(h, encoding='utf-8', newline='')
shutil.rmtree('nowa'); P('nowa.html').unlink()
