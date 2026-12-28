import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(a, b):
    global h
    assert h.count(a) == 1, f'{a}: {h.count(a)}'
    h = h.replace(a, b)
rep('content="38"', 'content="39"')
# 9: Strategia w dwoch krokach
rep("<summary>${k==='L'?'▲ Long':'▼ Short'}: kiedy wejść</summary>", "<summary></summary><b>1. Kiedy wejść</b>")
rep("<b>Kiedy zakończyć (0 = wyłączone)</b>", "<b>2. Kiedy wyjść (0 = wyłączone)</b>")
# 8: krotsze oceny (tylko na ekranie)
rep("/(^|[^e] )potwierdza się/.test(t)", "/potwierdzona/.test(t)")
rep("przy „potwierdza się”", "przy „potwierdzona”")
h = h.replace('</style>', '''
#stx details>summary{display:none}#stx[data-side=L] details:nth-of-type(2),#stx[data-side=L] #srS,#stx[data-side=S] details:nth-of-type(1),#stx[data-side=S] #srL{display:none}
#stx details>b{display:block;margin:14px 0 4px;font-size:16px}#side{display:flex;gap:8px;margin:12px 0}#side .btn{flex:1}.bdg{cursor:pointer}
main .card{border-radius:20px}main input,main select{border-radius:12px}#chart svg{max-height:420px}#busy{position:fixed;left:50%;transform:translateX(-50%);top:calc(70px + env(safe-area-inset-top,0px));z-index:30;background:var(--card);border:1px solid var(--ln);border-radius:99px;padding:8px 16px;font-size:13px;font-weight:600}#busy[hidden]{display:none}
</style>''', 1)
k = h.rindex('</script>')
h = h[:k] + r'''try{(()=>{const q=s=>document.querySelector(s),all=s=>document.querySelectorAll(s),main=q('main');
// 9: przelacznik Long / Short
const st=q('#stx'),side=document.createElement('div');side.id='side';const pick=k=>{st.dataset.side=k;side.innerHTML=['L','S'].map(s=>`<button type="button" class="btn${s===k?'':' s'}" data-side="${s}">${s==='L'?'▲ Long':'▼ Short'}</button>`).join('')};
side.onclick=e=>{const k=e.target.dataset.side;if(k)pick(k)};st.querySelector('#srL').parentNode.before(side);all('#stx details').forEach(d=>d.open=true);pick('L');
// 4: jak to policzono
const d=t=>t.slice(0,10).split('-').reverse().join('.'),n=v=>String(v||0).replace('.',',');
const how=()=>{const A=db.hc.filter(c=>c.o!=null),f=ng.cf;return A.length?`Okres: ${d(A[0].t)} do ${d(A.at(-1).t)}, świec: ${A.length}. Jedna pozycja naraz, wejście na otwarciu świecy po sygnale, stop loss przed take profit. Spread ${n(f.sp)}, noc Long ${n(f.nl)}%, Short ${n(f.ns)}%. Kontrakty: ${f.min||1}. Ocena z nowszych 30% danych.`:'Brak świec z cenami.'};
// 8: krotsze oceny z wyjasnieniem
const S=[['niepewna, może być przypadek','niepewna'],['nie potwierdza się','słaba'],['potwierdza się','potwierdzona']];
const X={'potwierdzona':'Zarabia na starszych i nowszych danych, a wynik trudno wyjaśnić przypadkiem.','niepewna':'Zarabia, ale to może być przypadek.','słaba':'Traci na starszych lub nowszych danych.','za mało':'Mniej niż 10 transakcji w którejś części danych.','NIE BRAĆ':'Brak sygnału, słaba strategia albo spóźnione wejście.','OSTROŻNIE':'Jest sygnał, ale strategia jest niepewna.','BRAĆ':'Jest sygnał i strategia jest potwierdzona.'};
function tidy(){obs.disconnect();
const w=document.createTreeWalker(main,NodeFilter.SHOW_TEXT);for(let t;t=w.nextNode();){let v=t.nodeValue;for(const[a,b]of S)v=v.split(a).join(b);if(v!==t.nodeValue)t.nodeValue=v}
const text=how();for(const box of[...all('#adv .it>.fold,#auto .it>.fold'),st]){let p=box.querySelector(':scope>.how');if(!p){p=document.createElement('details');p.className='how fold';p.innerHTML='<summary>Jak to policzono</summary><p class="mu sm"></p>';if(box===st){p.className='how';p.firstChild.style.display='list-item'}box.append(p)}const e=p.querySelector('p');if(e.textContent!==text)e.textContent=text}
obs.observe(main,{childList:true,subtree:true})}
const obs=new MutationObserver(tidy);tidy();
main.addEventListener('click',e=>{const b=e.target.closest('.bdg');if(!b)return;const k=Object.keys(X).find(k=>b.textContent.startsWith(k));if(k)toast(X[k])});
// 5: widoczny znak, ze trwa liczenie
const busy=document.createElement('div');busy.id='busy';busy.textContent='Liczę strategie…';busy.hidden=true;document.body.append(busy);
document.addEventListener('click',e=>{if(!e.target.closest('#nav,#sseg,#tab4,#rc'))return;busy.hidden=false;setTimeout(()=>busy.hidden=true,250)},true)})()}catch(e){console.error(e)}
''' + h[k:]
page.write_text(h, encoding='utf-8', newline='')
