import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(old, new):
    global h
    assert h.count(old) == 1, f'{old}: {h.count(old)}'
    h = h.replace(old, new)
rep("return[A,[['Moja strategia'", "const R=a=>{if(!a)return a;const n=a.x.neu;return{...a,x:{...a.x,v:n.n<10?'za mało danych':n.s<=0?'nie potwierdza się':n.t<2.6?'niepewna, może być przypadek':'potwierdza się'}}};return[A,[['Moja strategia'")
rep("mine)]]]}", "mine)]].map(([n,a],i)=>[n,i?R(a):a])]}")
rep("· ${a.x.v}<br>", "· nowsze ${z(a.x.neu.s)} · ${a.x.v}<br>")
i = h.index("function demo(){if(sessionStorage"); j = h.index("const go=()=>{draw();", i)
h = h[:i] + """function demo(){if(sessionStorage.getItem('ng-mode')!=='demo')return;const L=db.hc[db.hc.length-1];if(db.hc.length>1400&&L.t>=fl(now()-216e5))return;
let r=7;const rnd=()=>(r=r*48271%2147483647)/2147483647,T=[];for(let m=now();T.length<1500;m-=18e5){const t=fl(m);if(!isClosed(t))T.unshift(t)}
let p=3,d=1;db.hc=T.map(t=>{if(rnd()<.2)d=-d;const o=p,c=+(o+d*.008*rnd()+(rnd()-.5)*.016).toFixed(3);p=c;return{t,o,h:+(Math.max(o,c)+rnd()*.006).toFixed(3),l:+(Math.min(o,c)-rnd()*.006).toFixed(3),c,s:rnd()<.5?'g':'r'}});saveHC();
if(!localStorage.getItem(K+'-c')){Object.assign(ng.cf,{sp:.003,nl:.001,ns:.001,step:.001,val:10,qty:1});localStorage.setItem(K+'-c',JSON.stringify(ng.cf))}}
""" + h[j:]
rep('<meta name="app-version" content="20">', '<meta name="app-version" content="21">')
h += '''<style>#bell{position:relative}#bell b{position:absolute;top:-4px;right:-2px;background:var(--r);color:#fff;border-radius:9px;font-size:10px;padding:0 5px}@media(max-width:430px){h1{font-size:15px!important}.hd .btn{padding-left:6px;padding-right:6px}}
#nd{border:0;border-radius:20px;background:var(--card);color:var(--tx);width:min(360px,92vw);max-height:70vh}</style>
<dialog id="nd"></dialog><script>(()=>{
const q=s=>document.querySelector(s),J=(k,d)=>{try{return JSON.parse(localStorage.getItem(k))||d}catch(_){return d}},N=K+'-n',dt=t=>t.slice(0,10).split('-').reverse().join('.')+' '+t.slice(11);
const b=document.createElement('button');b.id='bell';b.type='button';b.className='btn s';b.ariaLabel='Powiadomienia';q('.hd').append(b);const nd=q('#nd');
const badge=()=>{const n=J(N,[]).filter(x=>!x.read).length;b.innerHTML='<svg width="18" height="18" viewBox="0 0 16 16" fill="currentColor"><path d="M8 1a4 4 0 0 1 4 4v3l1.5 3h-11L4 8V5a4 4 0 0 1 4-4zM6 12h4a2 2 0 0 1-4 0z"/></svg>'+(n?'<b>'+n+'</b>':'')};
const add=(id,txt)=>{const L=J(N,[]);if(L.some(x=>x.id===id))return;L.unshift({id,txt,at:fl(Date.now())});localStorage.setItem(N,JSON.stringify(L.slice(0,30)));badge();
if(window.Notification&&Notification.permission==='granted')navigator.serviceWorker.ready.then(r=>r.showNotification('NG Backtest',{body:txt,tag:id,icon:'icon-192.png'}))};
function check(){const[A]=ng.data(),L=A[A.length-1],p=J(K+'-p',null);
if(L&&Date.now()-Date.parse(L.t)<36e5)for(const k of['L','S'])if(ng.now(A,k,ng.st[k]))add(k+L.t,'Otwórz '+(k==='L'?'▲ Long':'▼ Short')+' (Moja strategia), świeca '+dt(L.t));
if(p){const r=ng.st[p.d>0?'L':'S'],s=A.slice(-14),M=r.u==1?p.p/100:r.u==2?s.reduce((a,x)=>a+x.h-x.l,0)/s.length:1,d=L&&Date.parse(L.t)>=p.t-18e5?(L.c-p.p)*p.d:0;
const why=r.tp&&d>=r.tp*M?'take profit':r.sl&&d<=-r.sl*M?'stop loss':r.x&&Date.now()-p.t>=r.x*18e5?'minęło '+r.x+' świec':'';if(why)add('c'+p.t+why,'Zamknij pozycję: '+why)}}
b.onclick=()=>{const L=J(N,[]),on=window.Notification&&Notification.permission==='granted';nd.innerHTML='<b>Powiadomienia</b>'+(L.map(x=>`<p class="sm">${x.txt}<br><small class="mu">${dt(x.at)}</small></p>`).join('')||'<p class="mu">Na razie nic.</p>')+'<p class="mu sm">Działają, gdy aplikacja jest uruchomiona. Telefon może ją uśpić w tle.</p><div class="bar">'+(on||!window.Notification?'':'<button type="button" class="btn" data-a="on">Włącz na telefonie</button>')+'<button type="button" class="btn s" data-a="x">Zamknij</button></div>';localStorage.setItem(N,JSON.stringify(L.map(x=>({...x,read:1}))));badge();nd.showModal()};
nd.onclick=async e=>{const a=e.target.dataset.a;if(!a)return;if(a==='on')await Notification.requestPermission();nd.close()};
badge();setTimeout(check,2500);setInterval(check,6e4);document.addEventListener('visibilitychange',check);document.addEventListener('click',e=>{if(e.target.closest('#nav,#npc,#tlr'))setTimeout(check,150)});
})();</script>
'''
page.write_text(h, encoding='utf-8', newline='')
