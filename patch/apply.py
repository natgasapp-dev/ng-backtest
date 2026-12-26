import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(a, b):
    global h
    assert h.count(a) == 1, f'{a}: {h.count(a)}'
    h = h.replace(a, b)
rep('content="33"', 'content="34"')
# 5: bez "?" przy polach
i = h.index("const H={'Portfel'"); end = "new MutationObserver(add).observe(q('main'),{childList:true,subtree:true});add();"
h = h[:i] + h[h.index(end, i) + len(end):]
rep(".qm{width:22px;height:22px;border-radius:50%;border:1px solid var(--ln);background:transparent;color:var(--bl);font-weight:700;margin-left:6px;padding:0}", "")
k = h.rindex('</script>')
h = h[:k] + r'''try{(()=>{const q=s=>document.querySelector(s);
const T={today:['Aktualna',[['Portfel','ile masz pieniędzy. „Wolne” to reszta po odjęciu otwartych pozycji.'],['Utwórz pozycję','zapisuje Twoją transakcję z wybraną strategią. Aplikacja niczego nie kupuje u brokera.'],['Zamknij','kończy pozycję i dopisuje ją do Dziennika.'],['Świece','ostatnia to teraz, „następna” pozwala sprawdzić „co jeśli”. Zmiany po „Edytuj świece”.'],['Trzy kropki','otwierają ceny i dane świecy.'],['Co teraz','karta każdej strategii z werdyktem i warunkami: ✓ spełniony, ✗ niespełniony.']]],
hist:['Historia',[['Świece','wybierasz dzień i zaznaczasz zielone lub czerwone. CSV wczytuje ceny.'],['Przegląd świec','rozpisuje jedną lub trzy sąsiednie świece. Dotknij świecę albo użyj strzałek.'],['Kalendarz','suma wyniku każdego dnia. Dotknij dzień, aby zobaczyć transakcje.'],['Porównanie','kolejność według starszych danych, nowsze ją sprawdzają.']]],
str:['Strategia',[['Moja','Twoje warunki wejścia i wyjścia, osobno Long i Short. Zmiany po „Edytuj”.'],['Automatyczne','aplikacja wybiera ustawienia z wielu wariantów.'],['Symulacja','reinwestowanie kontra stała kwota z wypłatami.'],['Wzorce','zdarzenia po kolei, po których cena zwykle szła w jedną stronę.'],['Trafność','procent transakcji z zyskiem.'],['Obsunięcie','największy spadek od szczytu zysków.'],['Profit factor','zyski podzielone przez straty. Powyżej 1 zarabia.'],['EMA 20','średnia z 20 świec. 20 to liczba świec, nie cena.'],['%R','miejsce ceny w zakresie 14 świec: −100 dno, 0 szczyt.'],['Wstęgi','pasmo wokół średniej, szersze przy większych wahaniach.'],['Jakość ostatnio','czy średni wynik na nowszych danych rośnie, czy spada.']]],
data:['Dane',[['Spread','procent ceny płacony przy każdej transakcji.'],['Opłata za noc','koszt trzymania przez północ, w punktach ceny.'],['Za przesunięcie o X dostaję Y','przelicza zmianę ceny na złote.'],['Przymusowe zamknięcie','przy takiej stracie (% kosztu kontraktu) broker zamyka pozycję.'],['Eksport i import','kopia świec, strategii, kosztów i pozycji.'],['Losuj dane','tylko w demo: nowe sztuczne świece do sprawdzenia strategii.']]]};
const V=[['BRAĆ','warunki są spełnione i strategia sprawdziła się na nowszych danych.'],['OSTROŻNIE','warunki spełnione, ale dobry wynik może być przypadkiem.'],['NIE BRAĆ','brak warunków, strategia traci, ma za mało danych albo ruch już częściowo minął.'],['Ile wydać','20% portfela przy „potwierdza się”, 5% przy „niepewna”, inaczej nic.'],['Pamiętaj','oceny liczą się z przeszłości i nie gwarantują zysku.']];
const P=l=>l.map(([a,b])=>`<p class="sm"><b>${a}</b>: ${b}</p>`).join('');
const C=[[30,115,140,'r'],[62,105,130,'g'],[94,92,118,'g'],[126,76,93,'g'],[158,72,88,'r'],[190,50,74,'g']].map(([x,a,b,c])=>`<line x1="${x+8}" y1="${a-7}" x2="${x+8}" y2="${b+7}" stroke="var(--${c})" stroke-width="2"/><rect x="${x}" y="${a}" width="16" height="${b-a}" rx="2" fill="var(--${c})"/>`).join('');
const S=`<svg viewBox="0 0 320 190" width="100%" font-size="11" fill="currentColor"><path d="M10 34H310" stroke="var(--g)" stroke-dasharray="5"/><text x="10" y="28">take profit: zamknięcie z zyskiem</text><path d="M10 162H310" stroke="var(--r)" stroke-dasharray="5"/><text x="10" y="176">stop loss: zamknięcie ze stratą</text><path d="M20 150L300 66" stroke="var(--bl)" fill="none"/><text x="262" y="92" fill="var(--bl)">EMA</text>${C}<text x="44" y="82">1. sygnał ↘</text><text x="134" y="136">↖ 2. wejście</text><text x="176" y="46">3. koniec po 3 świecach</text></svg>`;
const d=document.createElement('dialog');d.id='qhelp';document.body.append(d);
const show=all=>{const t=q('#nav .on').dataset.t;d.innerHTML=`<div class="bar"><button type="button" class="btn${all?' s':''}" data-h="0">Ta zakładka</button><button type="button" class="btn${all?'':' s'}" data-h="1">Cała aplikacja</button></div>${(all?Object.values(T):[T[t]]).map(([n,l])=>`<h3>${n}</h3>${P(l)}`).join('')}<h3>Brać czy nie brać</h3>${P(V)}<h3>Przykład transakcji Long</h3>${S}<p class="sm">Po sygnale (zamknięta świeca) wchodzisz na otwarciu następnej. Koniec następuje przy tym, co zdarzy się pierwsze.</p><button type="button" class="btn" data-h="x">Zamknij</button>`;if(!d.open)d.showModal();d.scrollTop=0};
d.onclick=e=>{const k=e.target.dataset.h;if(k==null)return;k==='x'?d.close():show(k==='1')};q('#tub').onclick=()=>show(false);
// 8: przeglad swiec
const card=document.createElement('div');card.className='card hcc';card.id='rv';q('#gg').closest('.card').after(card);let at=null,n=3;
const dt=t=>t.slice(0,10).split('-').reverse().join('.')+' '+t.slice(11),f=v=>v.toFixed(3);
function draw(){const A=db.hc.filter(c=>c.o!=null||c.k);if(!A.length){card.innerHTML='<b>Przegląd świec</b><p class="mu">Brak świec.</p>';return}
let i=A.findIndex(c=>c.t===at);if(i<0)i=A.length-1;at=A[i].t;const B=A.filter(c=>c.o!=null),ema=NG.ema(B,20);
const one=(k,name)=>{const c=A[k];if(!c)return`<div class="it"><b>${name}</b><p class="mu sm">Brak świecy.</p></div>`;const j=B.indexOf(c),up=c.o!=null?c.c>c.o:c.k==='g';let x='<br>Cen brak, znany jest tylko kolor.';
if(j>=0){const[lo,hi]=NG.bands(B,j,20),ch=c.c-c.o;x=`<br>Otwarcie ${f(c.o)} · zamknięcie ${f(c.c)}<br>Najwyżej ${f(c.h)} · najniżej ${f(c.l)}<br>Zmiana ${ch>0?'+':''}${f(ch)} (${(ch/c.o*100).toFixed(2)}%) · cały zasięg ${f(c.h-c.l)}<br>EMA 20: ${f(ema[j])}, zamknięcie ${c.c>ema[j]?'powyżej':'poniżej'}<br>%R: ${Math.round(NG.williams(B,j))} · wstęgi ${f(lo)} do ${f(hi)}`}
return`<div class="it sm"><b>${name}</b>: ${dt(c.t)} · <b class="${up?'pos':'neg'}">${up?'zielona (wzrost)':'czerwona (spadek)'}</b>${x}<br>Podświeczka: ${c.s==='g'?'zielona':c.s==='r'?'czerwona':'brak'}</div>`};
card.innerHTML=`<b>Przegląd świec</b><div class="bar"><button type="button" class="btn s" data-s="-1" aria-label="Wcześniejsza świeca">‹</button><button type="button" class="btn s" data-s="1" aria-label="Późniejsza świeca">›</button><button type="button" class="btn${n===1?'':' s'}" data-n="1">1 świeca</button><button type="button" class="btn${n===3?'':' s'}" data-n="3">3 świece</button></div>`+(n===1?one(i,'Wybrana'):one(i-1,'Poprzednia')+one(i,'Środkowa')+one(i+1,'Następna'))}
card.onclick=e=>{const{s,n:m}=e.target.dataset;if(m)n=+m;else if(s){const A=db.hc.filter(c=>c.o!=null||c.k),i=A.findIndex(c=>c.t===at);at=A[Math.max(0,Math.min(A.length-1,i+ +s))]?.t}else return;draw()};
document.addEventListener('click',e=>{const b=e.target.closest('#gg [data-gc]');if(b){at=b.dataset.gc;setTimeout(draw,60)}else if(e.target.closest('#nav,#tab4'))setTimeout(draw,60)},true);setTimeout(draw,1800);
})()}catch(e){console.error(e)}
''' + h[k:]
h = h.replace('</style>', '\n#qhelp{max-height:85vh;overflow:auto}\n</style>', 1)
page.write_text(h, encoding='utf-8', newline='')
