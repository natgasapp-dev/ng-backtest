import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(a, b, n=1):
    global h
    assert h.count(a) == n, f'{a}: {h.count(a)}'
    h = h.replace(a, b)
# 3: wejscie na otwarciu nastepnej swiecy
rep("const p=A[i].c,M=", "if(!A[i+1])continue;const p=A[i+1].o,M=")
rep("Date.parse(A[i].t.slice(0,10))", "Date.parse(A[i+1].t.slice(0,10))")
rep("push({t:A[i].t,v,k})", "push({t:A[i+1].t,v,k})")
rep("T.o={k,p,t:A[i].t,", "T.o={k,p,t:A[i+1].t,")
# 2: najwieksza doplata z wlasnej kieszeni
rep("P=0,top=0,dd=0;", "P=0,top=0,dd=0,own=0;")
rep("E=C;n++}}", "E=C;n++}own=Math.max(own,D-W)}")
rep("E,D,W,n,dd,roi:", "E,D,W,n,dd,own,roi:")
rep("['Największy spadek',z(x.dd)]", "['Największy spadek',z(x.dd)],['Z własnej kieszeni (maks.)',z(x.own)]")
# 6: dziennik zamknietych pozycji
rep("if(L)put('-pl',J('-pl',0)+net(x,L.c));", "if(L){const v=net(x,L.c);put('-pl',J('-pl',0)+v);put('-j',[{...x,end:Date.now(),ex:L.c,v},...J('-j',[])])}")
rep("data-new>Utwórz pozycję</button></div>`;c.innerHTML=h}", """data-new>Utwórz pozycję</button></div>`;const D=J('-j',[]);if(D.length)h+=`<details><summary>Dziennik (${D.length}) · ${z(D.reduce((s,x)=>s+x.v,0))}</summary>${D.map(x=>`<div class="it sm"><b class="${x.d>0?'pos':'neg'}">${x.d>0?'▲ Long':'▼ Short'}</b> · ${x.n} · ${x.q} kontr.<br>${dt(x.t)} po ${x.p} → ${dt(x.end)} po ${x.ex}<br><b class="${x.v<0?'neg':'pos'}">${z(x.v)}</b></div>`).join('')}</details>`;c.innerHTML=h}""")
rep("['s','c','ps','pl']", "['s','c','ps','pl','j']", 2)
rep('content="28"', 'content="29"')
# demo: przykladowa pozycja w nowym formacie
rep("localStorage.setItem(K+'-p',JSON.stringify({d:1,p:a.c,t}))", "localStorage.setItem(K+'-ps',JSON.stringify([{d:1,p:a.c,t,n:'Moja strategia',q:2}]))")
# 4: trzy podzakladki w Strategii
h = h.replace('</style>', '''
#str#str>#sseg{display:flex!important;gap:8px;margin-bottom:12px}#str#str[data-v="0"]>:is(#auto,#sim),#str#str[data-v="1"]>:is(#stx,#sim),#str#str[data-v="2"]>:is(#stx,#auto){display:none!important}
</style>''', 1)
i = h.rindex('</script>')
h = h[:i] + '''try{(()=>{const s=document.querySelector('#str'),g=document.createElement('div');g.id='sseg';
g.innerHTML=['Moja','Automatyczne','Symulacja'].map((n,i)=>`<button type="button" class="btn${i?' s':''}" data-i="${i}">${n}</button>`).join('');s.prepend(g);s.dataset.v=0;
g.onclick=e=>{const i=e.target.dataset.i;if(i==null)return;s.dataset.v=i;[...g.children].forEach(b=>b.className='btn'+(b===e.target?'':' s'));scrollTo(0,0)}})()}catch(e){console.error(e)}
''' + h[i:]
page.write_text(h, encoding='utf-8', newline='')
