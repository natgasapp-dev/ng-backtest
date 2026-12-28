import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(a, b):
    global h
    assert h.count(a) == 1, f'{a}: {h.count(a)}'
    h = h.replace(a, b)
rep('content="40"', 'content="41"')
# 17: przyblizanie, EMA, wstegi, dotkniecie transakcji
rep("c.id='chart';q('#today').prepend(c);let off=0,sel=0;", "c.id='chart';q('#today').prepend(c);let off=0,sel=0,N=60,view=null;")
rep("off=Math.max(0,Math.min(off,A.length-60));const V=A.slice(Math.max(0,A.length-off-60),A.length-off),", "off=Math.max(0,Math.min(off,A.length-N));const V=A.slice(Math.max(0,A.length-off-N),A.length-off),step=336/N,w=Math.max(1,step-1.4),")
rep("x=i=>4+i*5.6,at=", "x=i=>2+i*step+step/2,at=")
rep("let g=V.map((v,i)=>{", "const s0=A.length-off-V.length,E=NG.ema(A,20),line=(fn,col,dash)=>`<polyline fill=\"none\" stroke=\"var(${col})\" stroke-width=\"1\" stroke-dasharray=\"${dash}\" points=\"${V.map((v,i)=>x(i)+2+','+y(fn(s0+i))).join(' ')}\"/>`;view=[V,a,step];\nlet g=line(i=>E[i],'--bl','')+line(i=>NG.bands(A,i,20)[0],'--mu','3')+line(i=>NG.bands(A,i,20)[1],'--mu','3')+V.map((v,i)=>{")
rep('<rect x="${x(i)}" y="${y(Math.max(v.o,v.c))}" width="4"', '<rect x="${x(i)+2-w/2}" y="${y(Math.max(v.o,v.c))}" width="${w}"')
rep("c.onclick=e=>{const o=e.target.dataset.o;if(o){off+=+o;draw()}};", """c.onclick=e=>{const{o,n}=e.target.dataset;if(o){off+=Math.sign(+o)*Math.round(N/2);return draw()}if(n){N=+n;return draw()}
const svg=e.target.closest('svg');if(!svg||!view)return;const[V,a,step]=view,r=svg.getBoundingClientRect(),i=Math.round(((e.clientX-r.left)/r.width*370-4-step/2)/step),near=new Set(V.slice(Math.max(0,i-2),i+3).map(v=>v.t)),T=a.m.filter(t=>near.has(t.t)||near.has(t.x)),v=V[Math.max(0,Math.min(V.length-1,i))],f=z=>z.toFixed(3).replace('.',',');
c.querySelector('#ti').innerHTML=`<b>${dt(v.t)}</b> · O ${f(v.o)} · H ${f(v.h)} · L ${f(v.l)} · C ${f(v.c)}`+(T.map(t=>`<br>${t.k==='L'?'▲ Long':'▼ Short'}: ${dt(t.t)} do ${dt(t.x)}, <b class="${t.v<0?'neg':'pos'}">${ng.money(t.v)} zł</b>`).join('')||'<br>Brak transakcji w tym miejscu.')};""")
rep('<div class="bar"><button type="button" class="btn s" data-o="30">‹ Starsze</button>', '<p class="sm" id="ti">Dotknij wykres, żeby zobaczyć świecę i transakcję. Niebieska linia: EMA 20, przerywane: wstęgi.</p><div class="bar">${[30,60,120,240].map(k=>`<button type="button" class="btn${k===N?\'\':\' s\'}" data-n="${k}">${k}</button>`).join(\'\')}</div><div class="bar"><button type="button" class="btn s" data-o="30">‹ Starsze</button>')
# 2: walk-forward
rep("window.ngPicks=picks;", "window.ngPicks=picks;window.ngAll=()=>{picks();return all};")
h = h.replace('</style>', '\n#str#str[data-v="1"]>#wf{display:block!important}\n</style>', 1)
k = h.rindex('</script>')
h = h[:k] + r'''try{(()=>{const q=s=>document.querySelector(s),c=document.createElement('div');c.className='card';c.id='wf';q('#str').append(c);
const intro='<b>Walk-forward</b><p class="mu sm">Aplikacja 4 razy wybiera najlepszy wariant tylko na przeszłości i sprawdza go na kolejnym, niewidzianym okresie. To uczciwszy test niż pojedynczy wynik.</p>';
c.innerHTML=intro+'<div class="bar"><button type="button" class="btn" data-run>Uruchom</button></div>';
function run(){const[A]=ng.data(),all=ngAll();if(A.length<500){c.innerHTML=intro+'<p class="mu">Potrzeba co najmniej 500 świec z cenami.</p>';return}
const cut=p=>A[Math.min(A.length-1,Math.floor(A.length*p))].t,d=t=>t.slice(0,10).split('-').reverse().join('.'),P=[.4,.55,.7,.85,1],R=[];
for(let i=0;i<4;i++){const a=cut(P[i]),b=i<3?cut(P[i+1]):'9999';let best=null,top=-1e9;
for(const v of all){let s=0,n=0;for(const t of v.m)if(t.t<a){s+=t.v;n++}if(n>=10&&s>top){top=s;best=v}}
const T=best?best.m.filter(t=>t.t>=a&&t.t<b):[];R.push({a,b:i<3?b:A.at(-1).t,n:T.length,s:T.reduce((z,t)=>z+t.v,0)})}
const sum=R.reduce((z,r)=>z+r.s,0),good=R.filter(r=>r.s>0).length,max=Math.max(...R.map(r=>Math.abs(r.s)))||1,z=v=>ng.money(v)+' zł',ok=sum>0&&good>=3;
c.innerHTML=intro+`<div class="hdr"><span class="bdg ${ok?'g':'r'}">${ok?'Metoda przetrwała':'Metoda nie przetrwała'}</span><b class="${sum<0?'neg':'pos'}">${z(sum)}</b></div><p class="sm">Zyskowne okresy: ${good} z 4</p>`+R.map(r=>`<div class="sm">${d(r.a)} do ${d(r.b)}: <b>${z(r.s)}</b> (${r.n} transakcji)</div><div class="br ${r.s<0?'r':''}"><i style="width:${Math.abs(r.s)/max*100}%"></i></div>`).join('')+'<div class="bar"><button type="button" class="btn s" data-run>Przelicz</button></div>'}
c.onclick=e=>{if('run'in e.target.dataset)run()}})()}catch(e){console.error(e)}
''' + h[k:]
page.write_text(h, encoding='utf-8', newline='')
