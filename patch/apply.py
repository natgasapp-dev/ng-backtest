import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
assert h.count('<meta name="app-version" content="12">') == 1
h = h.replace('<meta name="app-version" content="12">', '<meta name="app-version" content="13">')
h += '''<style>#res,#fb,.oldf{display:none!important}#tlr{display:flex;gap:6px;overflow-x:auto;padding:8px 2px}
#tlr div{flex:0 0 38px;text-align:center;font-size:11px}#tlr button{display:block;width:100%;border:1px solid var(--ln);border-radius:8px;background:transparent;height:46px;padding:0}
#tlr button+button{height:16px;margin:4px 0}#tlr .g{background:var(--g)}#tlr .r{background:var(--r)}#tlr .now button{border:2px solid var(--bl)}#tlr .fut button{border:2px dashed var(--mu)}</style>
<script>(()=>{
const tf=document.querySelector('#tf'),old=tf.closest('.card');old.classList.add('oldf');
const card=document.createElement('div');card.className='card';card.innerHTML='<b>Świece</b><p class="mu sm">Dotknij: zielona, czerwona, pusta. Mała kratka to podświeczka (wolumen).</p><div id="tlr"></div><div id="tlo"></div>';old.before(card);
document.querySelectorAll('#today .card').forEach(c=>{if(c.textContent.trim().startsWith('Kalkulator'))c.classList.add('oldf')});
const row=card.querySelector('#tlr'),out=card.querySelector('#tlo'),NX={'':'g',g:'r',r:''};let fut='',fs='';
const col=c=>!c?'':c.o!=null?(c.c>c.o?'g':c.c<c.o?'r':''):c.k||'';
const now=()=>Math.floor(Date.now()/18e5)*18e5;
function draw(){const map=new Map(db.hc.map(c=>[c.t,c]));row.innerHTML='';
for(let i=11;i>=-1;i--){const t=fl(now()-i*18e5),c=map.get(t),f=i<0,d=document.createElement('div');d.className=f?'fut':i?'':'now';
const a=document.createElement('button'),b=document.createElement('button');a.type=b.type='button';a.className=f?fut:col(c);b.className=f?fs:(c&&c.s)||'';a.ariaLabel='Świeca '+t.slice(11);b.ariaLabel='Podświeczka '+t.slice(11);
a.onclick=()=>{if(f)fut=NX[fut];else if(c&&c.o!=null)return toast('Ta świeca ma ceny z importu.');else{hcPut(t,x=>{x.k=NX[x.k||'']||undefined});hcSoon()}draw()};
b.onclick=()=>{if(f)fs=NX[fs];else{hcPut(t,x=>{x.s=NX[x.s||'']||undefined});hcSoon()}draw()};
d.append(a,b,f?'następna':i?t.slice(11):'teraz '+t.slice(11));row.append(d)}
calc2(map)}
function calc2(map){const end=fl(now()),H=db.hc.filter(c=>col(c)),past=H.filter(c=>c.t<=end).map(c=>({k:col(c),s:c.s||''}));
if(fut)past.push({k:fut,s:fs});const last=past[past.length-1];if(!last){out.innerHTML='<p class="mu">Zaznacz świece, żeby zobaczyć szanse.</p>';return}
const A=H.map(c=>({k:col(c),s:c.s||''}));let best=null;
for(let L=1;L<=Math.min(20,past.length);L++){let g=0,n=0;const q=past.slice(-L);
for(let i=L;i<A.length;i++){if(q.every((x,j)=>A[i-L+j].k===x.k)&&(!last.s||A[i-1].s===last.s)){n++;if(A[i].k==='g')g++}}
if(n<10)break;best={L,n,p:Math.round(g/n*100)}}
out.innerHTML=best?`<p><b>${fut?'Jeśli następna będzie '+(fut==='g'?'zielona':'czerwona')+', kolejna po niej':'Następna świeca'}:</b><br><span class="pos">▲ zielona ${best.p}%</span> · <span class="neg">▼ czerwona ${100-best.p}%</span></p><p class="mu sm">Taki układ ostatnich ${best.L} świec wystąpił ${best.n} razy.</p>`:'<p class="mu">Za mało danych (mniej niż 10 podobnych układów).</p>'}
function demo(){if(sessionStorage.getItem('ng-mode')!=='demo')return;const L=db.hc[db.hc.length-1];if(db.hc.length>99&&L.t>=fl(now()-216e5))return;
let p=3,d=1,r=7;const rnd=()=>(r=r*48271%2147483647)/2147483647;db.hc=[];
for(let i=599;i>=0;i--){if(rnd()<.35)d=-d;const o=p,c=+(o+d*(.002+rnd()*.02)).toFixed(3),s=rnd()<.5?'g':'r';p=c;const t=fl(now()-i*18e5);
db.hc.push(i<24?{t,k:c>o?'g':'r',s}:{t,o,h:+(Math.max(o,c)+.005).toFixed(3),l:+(Math.min(o,c)-.005).toFixed(3),c,s})}saveHC()}
const go=()=>{draw();row.scrollLeft=row.scrollWidth};
setTimeout(()=>{demo();go()},1200);document.addEventListener('click',e=>{if(e.target.closest('#nav,#npc'))setTimeout(go,50)});
})();</script>
'''
page.write_text(h, encoding='utf-8', newline='')
