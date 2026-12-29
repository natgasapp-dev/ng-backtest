import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(a, b):
    global h
    assert h.count(a) == 1, f'{a}: {h.count(a)}'
    h = h.replace(a, b)
rep('content="42"', 'content="43"')
# 9: raport EIA jako zdarzenie we wzorcach
rep("['godzina 16–24', x => hour(x) >= 16]", "['godzina 16–24', x => hour(x) >= 16], ['raport EIA (czwartek 10:30 w Nowym Jorku)', x => window.ngEIA(Date.parse(x.t))]")
h = h.replace('</style>', '\n#str#str[data-v="0"]>#sens{display:block!important}#warn{border:2px solid var(--am)}#warn.stop{border-color:var(--r)}\n</style>', 1)
k = h.rindex('</script>')
h = h[:k] + r'''try{(()=>{const q=s=>document.querySelector(s),ny=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',minute:'numeric',hourCycle:'h23'});
window.ngEIA=ms=>{const p=Object.fromEntries(ny.formatToParts(ms).map(x=>[x.type,x.value]));return p.weekday==='Thu'&&+p.hour===10&&+p.minute===30};
// 15: limit straty (zamkniete pozycje) i ostrzezenie o raporcie
q('#cfg').insertAdjacentHTML('beforeend',[['ld','Dzienny limit straty (zł, 0 = brak)'],['lw','Tygodniowy limit straty (zł, 0 = brak)']].map(([k,t])=>`<label>${t}</label><input type="text" inputmode="decimal" data-k="${k}" value="${ng.cf[k]||0}">`).join(''));
const hit=()=>{let J=[];try{J=JSON.parse(localStorage.getItem(K+'-j'))||[]}catch(_){}const d=new Date();d.setHours(0,0,0,0);const w=d.getTime()-((d.getDay()+6)%7)*864e5,sum=f=>J.filter(x=>x.end>=f).reduce((s,x)=>s+x.v,0);
return ng.cf.ld&&-sum(d.getTime())>=ng.cf.ld?'Dzienny limit straty osiągnięty':ng.cf.lw&&-sum(w)>=ng.cf.lw?'Tygodniowy limit straty osiągnięty':''};
const c=document.createElement('div');c.className='card';c.id='warn';q('#today').prepend(c);
function warn(){const s=hit();let e=null;for(let t=Math.ceil(Date.now()/18e5)*18e5-18e5,i=0;i<48;i++,t+=18e5)if(ngEIA(t)){e=t;break}
const txt=(s?`<b class="neg">${s}.</b><p class="sm">Otwieranie nowych pozycji jest zablokowane. Limit zmienisz w „Dane”.</p>`:'')+(e?`<b>Raport EIA o zapasach gazu: ${new Date(e).toLocaleString('pl-PL',{day:'2-digit',month:'2-digit',year:'numeric',hour:'2-digit',minute:'2-digit'})}</b><p class="mu sm">Możliwe gwałtowne ruchy. W tygodniach ze świętami termin bywa inny.</p>`:'');c.hidden=!txt;c.classList.toggle('stop',!!s);if(c.innerHTML!==txt)c.innerHTML=txt}
window.addEventListener('click',e=>{if(e.target.closest('#pos [data-new],#pos [data-d]')&&hit()){e.stopPropagation();toast(hit()+'. Nie otwieram pozycji.');warn()}},true);
document.addEventListener('click',()=>setTimeout(warn,80));setTimeout(warn,500);setInterval(warn,6e4);
// 4: test wrazliwosci mojej strategii
const t=document.createElement('div');t.className='card';t.id='sens';q('#str').append(t);const intro='<b>Test wrażliwości</b><p class="mu sm">Zmienia po jednym ustawieniu. Dobra strategia zarabia także przy sąsiednich wartościach.</p>';
t.innerHTML=intro+'<div class="bar"><button type="button" class="btn" data-run>Sprawdź</button></div>';
function run(){const[A]=ng.data(),total=S=>['L','S'].reduce((s,k)=>s+ng.run(A,k,S).reduce((a,b)=>a+b,0),0),base=total(ng.st),R=[];
for(const[key,name,steps,used]of[['en','EMA',[-4,-2,2,4],'e'],['cn','liczba świec',[-1,1],'c'],['x','wyjście po świecach',[-2,2],'x'],['sl','stop loss',[-.5,.5],'sl'],['tp','take profit',[-.5,.5],'tp']]){if(!ng.st.L[used]&&!ng.st.S[used])continue;
for(const d of steps){const S=JSON.parse(JSON.stringify(ng.st));for(const k of['L','S'])if(S[k][used])S[k][key]=Math.max(1*(key!=='sl'&&key!=='tp'),S[k][key]+d);R.push({n:`${name} ${d>0?'+':'−'}${String(Math.abs(d)).replace('.',',')}`,s:total(S)})}}
const good=R.filter(r=>r.s>0).length,ok=base>0&&R.length&&good/R.length>=.8,m=Math.max(Math.abs(base),...R.map(r=>Math.abs(r.s)))||1,row=(n,s)=>`<div class="sm">${n}: <b class="${s<0?'neg':'pos'}">${ng.money(s)} zł</b></div><div class="br ${s<0?'r':''}"><i style="width:${Math.abs(s)/m*100}%"></i></div>`;
t.innerHTML=intro+`<div class="hdr"><span class="bdg ${ok?'g':'r'}">${ok?'Stabilna':'Wrażliwa'}</span><span class="sm">Na plusie: ${good} z ${R.length}</span></div>`+row('Twoje ustawienia',base)+R.map(r=>row(r.n,r.s)).join('')+'<div class="bar"><button type="button" class="btn s" data-run>Sprawdź ponownie</button></div>'}
t.onclick=e=>{if('run'in e.target.dataset)run()}})()}catch(e){console.error(e)}
''' + h[k:]
page.write_text(h, encoding='utf-8', newline='')
