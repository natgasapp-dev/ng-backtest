import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(a, b):
    global h
    assert h.count(a) == 1, f'{a}: {h.count(a)}'
    h = h.replace(a, b)
rep('content="31"', 'content="32"')
# 13: wyjscie po czasie nie jest obowiazkowe
i = h.index("const a = i + 1, b = a + p.bars - 1;"); j = h.index("free = b;", i)
h = h[:i] + """const a = i + 1; let b = a + p.bars - 1, x;
        if (i < free || a >= c.length) continue;
        if (p.bars) { if (b >= c.length) continue; x = c[b].c; }
        else {
          const m = NG.range(c, i), o = c[a].o, sl = o - p.side * p.sl * m, tp = o + p.side * p.tp * m;
          for (b = a; b < c.length; b++) { const y = c[b]; if (p.side > 0 ? y.l <= sl : y.h >= sl) { x = sl; break; } if (p.side > 0 ? y.h >= tp : y.l <= tp) { x = tp; break; } }
          if (x === undefined) continue;
        }
        (c[a].t < cut ? train : test).push(p.side * (x - c[a].o) - spreadPct / 100 * c[a].o);
        """ + h[j:]
rep("const found = [], used = new Set();", "for (const { p } of top()) [[2, 2], [4, 2], [4, 4]].forEach(([tp, sl]) => run({ ...p, bars: 0, tp, sl }));\n  const found = [], used = new Set();")
rep("wyjście po ${p.bars} świecach</div>", "${p.bars?'wyjście po '+p.bars+' świecach':'bez limitu czasu: take profit '+p.tp+'×, stop loss '+p.sl+'× zasięgu świecy'}</div>")
# 4: wiecej objasnien
rep("const H={", "const H={'Portfel':'Twoje pieniądze i wolne środki po odjęciu otwartych pozycji.','Co teraz':'Werdykt każdej strategii dla ostatniej świecy.','Wszystkie strategie':'Porównanie zysku przy reinwestowaniu i przy stałej kwocie.','Symulacja':'Co by było z Twoją kwotą na historii transakcji.','Wzorce':'Zdarzenia następujące po sobie, po których cena zwykle szła w jedną stronę.','automatyczne':'Aplikacja sama wybiera ustawienia z wielu wariantów.','Kalendarz':'Wynik strategii dzień po dniu.','Koszty':'Opłaty i przelicznik punktów na złote.','Świece':'Zielona: cena wzrosła, czerwona: spadła.','Ostatnie świece':'Kolor świec wymagany przed wejściem.','Ile świec':'Ile świec tego koloru z rzędu.','Po ilu':'Po tylu świecach pozycja się zamyka. 0 = bez limitu.','TP i SL':'W jakich jednostkach podajesz take profit i stop loss.','przeciwnym':'Zamknij, gdy pojawi się sygnał w drugą stronę.','Część kwoty':'Jaki procent kwoty idzie w jedną transakcję.','Stała kwota':'Kwota, którą stale trzymasz na koncie.','Minimalna ilość':'Najmniejsza pozycja, jaką przyjmuje broker.','Koszt 1':'Ile pieniędzy blokuje jeden kontrakt.','Przymusowe':'Przy takiej stracie broker sam zamyka pozycję.','Za przesunięcie':'Zmiana ceny, za którą dostajesz kwotę obok.','dostaję':'Kwota za jedną taką zmianę ceny na 1 kontrakcie.','Masz pieniędzy':'Kapitał, od którego liczona jest sugestia.','Czego chcesz':'Kryterium wyboru strategii pod Ciebie.','Transakcje':'Liczba transakcji w historii.',")
rep("'main label,main .tg small,main summary'", "'main label,main .tg small,main summary,main .card>b'")
h = h.replace('</style>', '\n.lt{display:flex;gap:6px;margin:8px 0}.lt select{flex:1;min-width:0}\n</style>', 1)
# 10: sortowanie i filtry na kazdej liscie
k = h.rindex('</script>')
h = h[:k] + r'''try{(()=>{const main=document.querySelector('main'),S={};
const L={adv:'#adv .it',auto:'#auto .it',wzr:'#wzr .it',k4:'#k4 .rw',pos:'#pos details .it',sima:'#sima .it'};
const F={adv:['Long','Short','BRAĆ','+','potwierdza'],auto:['+','potwierdza'],wzr:['Long','Short','BRAĆ','potwierdza'],k4:['+','potwierdza'],pos:['Long','Short','+'],sima:['+']},N={Long:'tylko Long',Short:'tylko Short','BRAĆ':'tylko BRAĆ','+':'tylko na plusie',potwierdza:'tylko potwierdzone'};
const val=(e,by)=>{const t=e.textContent;if(by==='w')return +(t.match(/[+-]?\d+(\.\d+)?(?= zł)/g)||[0]).at(-1);if(by==='t')return +(t.match(/rafność[^\d]{0,12}(\d+)%/)||[0,0])[1];return 0};
const opt=(o,v)=>o.map(([k,t])=>`<option value="${k}"${k===v?' selected':''}>${t}</option>`).join('');
const obs=new MutationObserver(()=>run());
function run(){obs.disconnect();for(const[id,sel]of Object.entries(L)){const items=[...document.querySelectorAll(sel)].filter(e=>id!=='k4'||e.textContent.includes('starsze'));if(!items.length)continue;
const st=S[id]||(S[id]={s:'',f:''}),box=items[0].parentNode;let bar=box.querySelector(':scope>.lt');
if(!bar){items.forEach((e,i)=>e.dataset.o=i);bar=document.createElement('div');bar.className='lt';bar.innerHTML=`<select aria-label="Sortowanie" data-s>${opt([['','Sortuj: domyślnie'],['w','Sortuj: wynik'],['t','Sortuj: trafność'],['n','Sortuj: nazwa']],st.s)}</select><select aria-label="Filtr" data-f>${opt([['','Pokaż: wszystkie'],...F[id].map(k=>[k,N[k]])],st.f)}</select>`;bar.onchange=e=>{st['s'in e.target.dataset?'s':'f']=e.target.value;run()};box.insertBefore(bar,items[0])}
const order=[...items].sort((a,b)=>st.s==='n'?a.textContent.localeCompare(b.textContent,'pl'):st.s?val(b,st.s)-val(a,st.s):a.dataset.o-b.dataset.o);
if(order.some((e,i)=>e!==items[i])){const after=items.at(-1).nextSibling;order.forEach(e=>box.insertBefore(e,after))}
for(const e of items){const t=e.textContent,f=st.f,badge=e.querySelector('.bdg')?.textContent||'';e.style.display=!f||(f==='+'?val(e,'w')>0:f==='BRAĆ'?badge.startsWith('BRAĆ'):f==='potwierdza'?/(^|[^e] )potwierdza się/.test(t):(e.querySelector('.hdr')||e.querySelector('b'))?.textContent.includes(f))?'':'none'}}
obs.observe(main,{childList:true,subtree:true})}
run()})()}catch(e){console.error(e)}
''' + h[k:]
page.write_text(h, encoding='utf-8', newline='')
