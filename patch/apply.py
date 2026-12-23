import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(old, new):
    global h
    assert h.count(old) == 1, f'{old}: {h.count(old)}'
    h = h.replace(old, new)
a = h.index("const op=document.querySelector('#op'),c=document.createElement('div')")
h = h[:a] + h[h.index("document.querySelectorAll('#today summary')", a):]
rep("if(!db.e.length)dm.click()", "")
rep('<meta name="app-version" content="13">', '<meta name="app-version" content="14">')
h += '''<style>#npc{display:block}#op,#hsub,#str>*:not(#stx),#hist>*:not(.hcc){display:none!important}#hist#hist>.hcc{display:block!important}
#npc input,#stx input,#stx select{width:100%;margin:4px 0 8px}#stx summary{font-weight:700;margin:12px 0}</style>
<script>(()=>{
const q=s=>document.querySelector(s),J=(k,d)=>{try{return JSON.parse(localStorage.getItem(k))||d}catch(_){return d}},put=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(_){toast('Nie udało się zapisać!')}};
const F=[['c','Ostatnie świece','zielone','czerwone','cn','Ile świec'],['e','Cena względem EMA','powyżej','poniżej','en','Okres EMA'],['w','Williams %R','poniżej','powyżej','wn','Poziom %R'],['b','Wstęga Bollingera','dotyka dolnej','dotyka górnej','bn','Okres wstęgi'],['v','Podświeczka','zielona','czerwona']];
const L={c:1,cn:2,e:1,en:20,w:0,wn:-80,b:0,bn:20,v:0,x:6,tp:0,sl:0,o:0},st=J(K+'-s',{L,S:{...L,c:2,e:2,wn:-20}});
function data(){const A=db.hc.filter(c=>c.o!=null||c.k),R=A.filter(c=>c.o!=null),real=R.length>=30;const step=real?R.reduce((a,x)=>a+Math.abs(x.c-x.o),0)/R.length:1;let p=real?R[0].o:0;
return[A.map(x=>{if(x.o!=null){p=x.c;return x}const o=p;p+=x.k==='g'?step:-step;return{o,c:p,h:Math.max(o,p),l:Math.min(o,p),s:x.s}}),real?'pkt':'świec']}
const ema=(A,n)=>{let e;return A.map(x=>e=e==null?x.c:e+(x.c-e)*2/(n+1))};
const wr=(A,i)=>{const s=A.slice(Math.max(0,i-13),i+1),hi=Math.max(...s.map(x=>x.h)),lo=Math.min(...s.map(x=>x.l));return hi>lo?(hi-A[i].c)/(hi-lo)*-100:-50};
const bb=(A,i,n)=>{const s=A.slice(Math.max(0,i-n+1),i+1).map(x=>x.c),m=s.reduce((a,b)=>a+b,0)/s.length,d=Math.sqrt(s.reduce((a,b)=>a+(b-m)**2,0)/s.length);return[m-2*d,m+2*d]};
function sig(A,E,i,r){const x=A[i];if(!x||!(r.c||r.e||r.w||r.b||r.v))return false;
if(r.c)for(let j=0;j<Math.max(1,r.cn);j++){const y=A[i-j];if(!y||!(r.c==1?y.c>y.o:y.c<y.o))return false}
if(r.e&&!(r.e==1?x.c>E[i]:x.c<E[i]))return false;
if(r.w&&!(r.w==1?wr(A,i)<r.wn:wr(A,i)>r.wn))return false;
if(r.b){const[lo,up]=bb(A,i,r.bn);if(!(r.b==1?x.l<=lo:x.h>=up))return false}
return !r.v||x.s===(r.v==1?'g':'r')}
function run(A,k){const r=st[k],o=st[k==='L'?'S':'L'],d=k==='L'?1:-1,E=ema(A,r.en),E2=ema(A,o.en),T=[];
for(let i=20;i<A.length;i++){if(!sig(A,E,i,r))continue;const p=A[i].c;for(let j=i+1;j<A.length;j++){const x=A[j];let v=null;
if(r.sl&&(d>0?x.l<=p-r.sl:x.h>=p+r.sl))v=-r.sl;else if(r.tp&&(d>0?x.h>=p+r.tp:x.l<=p-r.tp))v=r.tp;else if((r.x&&j-i>=r.x)||(r.o&&sig(A,E2,j,o)))v=d*(x.c-p);
if(v!=null){T.push(v);i=j;break}}}return T}
const sec=document.createElement('div');sec.id='stx';sec.className='card';q('#str').prepend(sec);
const num=(k,f,t)=>`<label>${t}</label><input type="number" step="any" data-s="${k}" data-k="${f}" value="${st[k][f]}">`;
const sel=(k,f,t,o)=>`<label>${t}</label><select data-s="${k}" data-k="${f}">${o.map((n,i)=>`<option value="${i}"${st[k][f]==i?' selected':''}>${n}</option>`).join('')}</select>`;
sec.innerHTML='<b>Moja strategia</b>'+['L','S'].map(k=>`<details open><summary>${k==='L'?'▲ Long':'▼ Short'}: kiedy wejść</summary>${F.map(f=>sel(k,f[0],f[1],['nie używam',f[2],f[3]])+(f[4]?num(k,f[4],f[5]):'')).join('')}<b>Kiedy zakończyć (0 = wyłączone)</b><br>${num(k,'x','Po ilu świecach')}${num(k,'tp','Take profit')}${num(k,'sl','Stop loss')}${sel(k,'o','Przy przeciwnym sygnale',['nie','tak'])}<div id="sr${k}"></div></details>`).join('');
function results(){const[A,u]=data();['L','S'].forEach(k=>{const T=run(A,k),s=T.reduce((a,b)=>a+b,0);q('#sr'+k).innerHTML=`<p><b class="${s<0?'neg':'pos'}">Wynik: ${+s.toFixed(3)} ${u}</b><br>Transakcje: ${T.length} · trafność: ${T.length<10?'za mało danych':Math.round(T.filter(v=>v>0).length/T.length*100)+'%'}</p>`})}
sec.oninput=e=>{const d=e.target.dataset;st[d.s][d.k]=Number(e.target.value)||0;put(K+'-s',st);results();upd()};
const card=document.createElement('div');card.id='npc';card.className='card';q('#op').before(card);
let pos=J(K+'-p',null),want=false,qty=1,pp=1,cur=null;
function form(){const l=db.hc.filter(c=>c.o!=null).pop();cur=l?l.c:'';document.body.classList.toggle('np',!pos&&!want);
const inp=(id,t,v)=>`<label>${t}</label><input type="number" step="any" id="${id}" value="${v}">`;
card.innerHTML=!pos&&!want?'<b>Brak otwartej pozycji</b><div class="bar"><button type="button" class="btn" data-a="new">Utwórz pozycję</button></div>':
`<b>${pos?(pos.d>0?'▲ LONG':'▼ SHORT')+' od '+pos.p:'Nowa pozycja'}</b><br>${inp('pc','Cena teraz',cur)}${inp('pq','Ilość (kontrakty)',qty)}${inp('pv','Kwota za 1 punkt ceny',pp)}<div id="pl"></div><div id="sig" class="mu sm"></div><div class="bar">${pos?'<button type="button" class="btn s" data-a="end">Zamknij pozycję</button>':'<button type="button" class="btn" data-a="L">▲ Otwórz Long</button><button type="button" class="btn s" data-a="S">▼ Otwórz Short</button>'}</div>`;upd()}
function upd(){if(!q('#sig'))return;const[A,u]=data(),i=A.length-1,x=A[i];if(!x){q('#sig').textContent='Brak świec.';return}
const s=['L','S'].filter(k=>sig(A,ema(A,st[k].en),i,st[k])).map(k=>k==='L'?'▲ Long':'▼ Short'),[lo,up]=bb(A,i,20);
q('#sig').innerHTML=`<b>Sygnał teraz: ${s.join(' i ')||'brak'}</b>`+(u==='pkt'?`<br>EMA 20: ${ema(A,20)[i].toFixed(3)} · %R: ${Math.round(wr(A,i))} · wstęgi: ${lo.toFixed(3)}–${up.toFixed(3)}`:'');
if(pos&&q('#pc').value!==''){const d=(q('#pc').value-pos.p)*pos.d,r=st[pos.d>0?'L':'S'],n=Math.floor((Date.now()-pos.t)/18e5);
const why=r.tp&&d>=r.tp?'take profit':r.sl&&d<=-r.sl?'stop loss':r.x&&n>=r.x?'minęło '+n+' świec':'';
q('#pl').innerHTML=`<p><b class="${d<0?'neg':'pos'}">Wynik: ${+(d*qty*pp).toFixed(3)}</b>${why?'<br><b>Czas zamknąć: '+why+'</b>':''}</p>`}}
card.oninput=e=>{if(e.target.id==='pq')qty=+e.target.value;if(e.target.id==='pv')pp=+e.target.value;upd()};
card.onclick=e=>{const a=e.target.dataset.a;if(!a)return;if(a==='new')want=true;else if(a==='end'){pos=null;want=false}else{const p=q('#pc').value;if(p==='')return toast('Wpisz cenę.');pos={d:a==='L'?1:-1,p:+p,t:Date.now()};want=false}put(K+'-p',pos);form()};
const dm=q('#dm');[...dm.parentNode.children].forEach(b=>{if(b.textContent!=='Zmień tryb')b.hidden=true});
const all=()=>{form();results()};all();setTimeout(all,1500);
document.addEventListener('click',e=>{if(e.target.closest('#nav,#tlr'))setTimeout(()=>{results();upd()},80)});
})();</script>
'''
page.write_text(h, encoding='utf-8', newline='')
