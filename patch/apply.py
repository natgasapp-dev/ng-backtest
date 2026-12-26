import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(a, b):
    global h
    assert h.count(a) == 1, f'{a}: {h.count(a)}'
    h = h.replace(a, b)
rep('content="32"', 'content="33"')
# 4, 9, 11: pelny opis wejsc i wyjsc
rep("window.ngTrend=trend;", r"""window.ngTrend=trend;
const desc=S=>{const col={1:'zielone (zamknięcie wyżej niż otwarcie)',2:'czerwone (zamknięcie niżej niż otwarcie)'},m=v=>String(v).replace('-','−');
const side=(k,n,o)=>{const r=S[k],unit=['pkt ceny','% ceny wejścia','× średni zasięg świecy'][r.u||0],up=k==='L';
const en=[r.c&&`ostatnie ${r.cn} świece z rzędu ${col[r.c]}`,r.e&&`zamknięcie ${r.e==1?'powyżej':'poniżej'} EMA ${r.en} (od linii ${r.e==1?'w górę, bez górnej':'w dół, bez dolnej'} granicy)`,r.w&&`%R w przedziale ${r.w==1?'od −100 do '+m(r.wn):'od '+m(r.wn)+' do 0'} (bez samej granicy ${m(r.wn)})`,r.b&&`${r.b==1?'dołek świecy na dolnej wstędze lub niżej':'szczyt świecy na górnej wstędze lub wyżej'} (okres ${r.bn})`,r.v&&`podświeczka ${r.v==1?'zielona':'czerwona'}`].filter(Boolean);
const ex=[r.sl&&`stop loss ${r.sl} ${unit} ${up?'poniżej':'powyżej'} wejścia`,r.tp&&`take profit ${r.tp} ${unit} ${up?'powyżej':'poniżej'} wejścia`,r.x&&`po ${r.x} świecach`,r.o&&`gdy pojawi się sygnał ${o}`].filter(Boolean);
return`<p class="sm"><b class="${up?'pos':'neg'}">Kiedy ${n}:</b> ${en.length?en.join(' <b>i</b> ')+'. Wejście na otwarciu następnej świecy.':'nigdy (brak warunków).'}<br><b>Koniec ${n}:</b> ${ex.length?ex.join(' <b>albo</b> ')+' (to, co nastąpi pierwsze).':'brak warunku, więc transakcja się nie zamyka.'}<br>Odwrócenie: ${r.o?'tak, przeciwny sygnał zamyka pozycję':'nie'}.</p>`};
return side('L','Long','Short')+side('S','Short','Long')};window.ngDesc=desc;""")
rep("function results(){const[A]=data()", "function results(){(q('#stdesc')||sec.insertBefore(Object.assign(document.createElement('div'),{id:'stdesc'}),sec.querySelector('details'))).innerHTML=desc(st);const[A]=data()")
rep('<div class="mu sm">${why(a.S.L)} · Short odwrotnie</div>', "${ngDesc(a.S)}")
rep("${k?chips(A,a.S,k):", "<details><summary>Kiedy otworzyć i zamknąć</summary>${ngDesc(a.S)}</details>${k?chips(A,a.S,k):")
# 1, 2: losowanie w Danych, zmienia dane calej aplikacji
rep("+(demo?btn('Losuj z ukrytym wzorcem','h')+btn('Losuj czysty przypadek','r'):'')", "")
rep("if(sessionStorage.getItem('ng-mode')!=='demo')return;const L=db.hc[db.hc.length-1];", "if(sessionStorage.getItem('ng-mode')!=='demo'||localStorage.getItem(K+'-rnd'))return;const L=db.hc[db.hc.length-1];")
# 3: procent przy przymusowym zamknieciu
rep("setTimeout(()=>{if(ng.cf.pct)return;", "const so=q('#cfg [data-k=so]'),sh=()=>so.value=String(ng.cf.so||0).replace('.',',')+' %';so.type='text';so.inputMode='decimal';so.onfocus=()=>so.value=ng.cf.so||'';so.onblur=sh;sh();\nsetTimeout(()=>{if(ng.cf.pct)return;")
# 7: testowe powiadomienie
rep("""'<button type="button" class="btn s" data-a="x">Zamknij</button></div>';""", """'<button type="button" class="btn s" data-a="test">Wyślij testowe</button><button type="button" class="btn s" data-a="x">Zamknij</button></div>';""")
rep("if(a==='on')await Notification.requestPermission();nd.close()", "if(a==='on')await Notification.requestPermission();if(a==='test'){if(!window.Notification)toast('Ta przeglądarka nie obsługuje powiadomień.');else if(await Notification.requestPermission()!=='granted')toast('Powiadomienia są zablokowane w ustawieniach.');else{add('test'+Date.now(),'Testowe powiadomienie z NG Backtest');toast('Wysłano testowe powiadomienie.')}}nd.close()")
# 6: kilka filtrow naraz
i = h.index('<select aria-label="Filtr" data-f>'); j = h.index('box.insertBefore(bar,items[0])', i)
h = h[:i] + """`+F[id].map(k=>`<button type="button" class="chip${st.f.includes(k)?' on':''}" data-k="${k}">${N[k]}</button>`).join('');bar.onchange=e=>{st.s=e.target.value;run()};bar.onclick=e=>{const k=e.target.dataset.k;if(!k)return;st.f=st.f.includes(k)?st.f.replace(k+'|',''):st.f+k+'|';e.target.classList.toggle('on');run()};""" + h[j:]
i = h.index("for(const e of items){const t=e.textContent,f=st.f"); j = h.index('obs.observe(main', i)
h = h[:i] + """for(const e of items){const t=e.textContent,badge=e.querySelector('.bdg')?.textContent||'',fs=st.f.split('|').filter(Boolean),side=fs.filter(f=>f==='Long'||f==='Short');
const ok=f=>f==='+'?val(e,'w')>0:f==='BRAĆ'?badge.startsWith('BRAĆ'):f==='potwierdza'?/(^|[^e] )potwierdza się/.test(t):(e.querySelector('.hdr')||e.querySelector('b'))?.textContent.includes(f);
e.style.display=(!side.length||side.some(ok))&&fs.filter(f=>!side.includes(f)).every(ok)?'':'none'}}
""" + h[j:]
# 10: odstepy na telefonie
h = h.replace('</style>', '''
#sseg .btn{min-width:72px}.lt{flex-wrap:wrap}.chip{border:1px solid var(--ln);border-radius:99px;padding:0 14px;min-height:40px;background:transparent;color:var(--tx)}.chip.on{background:var(--bl);color:#fff}
@media(max-width:600px){.bar,.lt,.chips{gap:10px;flex-wrap:wrap}main .btn{min-height:48px}main label{display:block;margin-top:12px}.it{padding:18px 0}.tg{gap:10px}main summary{padding:12px 0}#tlr{gap:10px}main .card{margin-bottom:16px}}
</style>''', 1)
k = h.rindex('</script>')
h = h[:k] + r'''try{(()=>{if(sessionStorage.getItem('ng-mode')!=='demo')return;const bar=document.querySelector('#dm').parentNode;
for(const[t,hid]of[['Losuj dane z ukrytym wzorcem',true],['Losuj dane czysto losowe',false]]){const b=document.createElement('button');b.type='button';b.className='btn s';b.textContent=t;bar.append(b);
b.onclick=()=>{const s=Wzorce.sample(Date.now(),hid),c=s.candles;for(let i=c.length-1,m=Math.floor(Date.now()/18e5)*18e5;i>=0;m-=18e5){const d=NG.fmt(new Date(m));if(!isClosed(d))c[i--].t=d}
localStorage.setItem(K+'-rnd',s.secret);localStorage.setItem(K+'-ps','[]');localStorage.setItem(K+'-n','[]');db.hc=c;idbSet('hc'+K.slice(14),c).then(()=>{sessionStorage.setItem('ng-tab','data');location.reload()})}}
const r=localStorage.getItem(K+'-rnd');if(r){const d=document.createElement('details');d.innerHTML='<summary>Pokaż, co jest ukryte w danych</summary><p></p>';d.querySelector('p').textContent=r;bar.after(d)}})()}catch(e){console.error(e)}
''' + h[k:]
page.write_text(h, encoding='utf-8', newline='')
