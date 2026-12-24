import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
assert h.count('<meta name="app-version" content="21">') == 1
h = h.replace('<meta name="app-version" content="21">', '<meta name="app-version" content="22">')
i = h.rindex('<script>', 0, h.index("return d}},put=(k,v)=>"))
h = h[:i] + """<script>if(sessionStorage.getItem('ng-mode')==='demo'&&!localStorage.getItem(K+'-seed')){const put=(x,v)=>localStorage.setItem(K+x,JSON.stringify(v)),L={c:1,cn:2,e:1,en:20,w:0,wn:-80,b:0,bn:20,v:0,x:6,tp:3,sl:2,o:1,u:2};
put('-s',{L,S:{...L,c:2,e:2,wn:-20}});put('-c',{sp:.003,nl:.001,ns:.001,step:.001,val:10,qty:2});put('-a',{g:2,hit:50,dd:500,min:1});localStorage.setItem(K+'-seed','1')}</script>
""" + h[i:]
h += """<script>if(sessionStorage.getItem('ng-mode')==='demo')setTimeout(()=>{const A=db.hc,n=A.length;if(n<100)return;
const pick=(a,i)=>{const v=a[i%a.length];return Array.isArray(v)?v[0]:v},pr=(i,p)=>{const s=A.slice(Math.max(0,i-p+1),i+1),hi=Math.max(...s.map(x=>x.h)),lo=Math.min(...s.map(x=>x.l));return Math.round((hi-A[i].c)/(hi-lo||1)*-100)};
if(A.some(x=>x.pq==null)){A.forEach((x,i)=>Object.assign(x,{k:x.c>x.o?'g':'r',pq:pr(i,14),pw:pr(i,21),pe:pick(EM,i>>2),pv:pick(OPT.vol,i>>1),pp:['lo','eq','hi'][i%3],dr:A[Math.min(i+3,n-1)].c>x.c?'up':'down',wl:pick(OPT.willy,i>>2),bn:pick(TN,i>>3),wk:pick(TN,i>>4),m:i%8<4?'0':'3'}));saveHC();drawDay();drawHC()}
if(!localStorage.getItem(K+'-seed2')){const a=A[n-4],t=Date.parse(a.t);localStorage.setItem(K+'-p',JSON.stringify({d:1,p:a.c,t}));
localStorage.setItem(K+'-n',JSON.stringify([{id:'d1',txt:'Otwórz ▲ Long (Moja strategia)',at:a.t},{id:'d2',txt:'Zamknij pozycję: take profit',at:A[n-60].t,read:1}]));localStorage.setItem(K+'-seed2','1');setTimeout(()=>location.reload(),600)}},1600)</script>
"""
page.write_text(h, encoding='utf-8', newline='')
