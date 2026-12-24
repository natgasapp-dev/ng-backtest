import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
i = h.index("P.slice(1).map(([n,a])=>a?"); j = h.index("function drawB(){", i)
h = h[:i] + """P.slice(1).map(([n,a])=>{if(!a)return`<div class="it"><b>${n}</b><div class="mu sm">Żadna nie spełnia warunków albo za mało danych.</div></div>`;const x=a.x,v=x.v;
return`<div class="it"><div class="hdr"><b>${n}</b><span class="bdg ${v==='potwierdza się'?'g':v.startsWith('niepewna')?'a':'r'}">${v}</span></div><div class="mu sm">${why(a.S.L)} · Short odwrotnie</div>${tiles([['Trafność',Math.round(x.all.hit*100)+'%'],['Obsunięcie',ng.money(x.all.dd)+' zł'],['Nowsze dane',z(x.neu.s)],['Profit factor',x.all.pf]])}${bar(x.all.hit*100)}${tiles([['1 dzień',1],['7 dni',7],['30 dni',30],['Całość',1e5]].map(([t,d])=>[t,z(a.m.filter(v=>Date.parse(v.t)>end-d*864e5).reduce((s,v)=>s+v.v,0))]))}</div>`}).join('')}
""" + h[j:]
assert h.count('<meta name="app-version" content="25">') == 1
h = h.replace('<meta name="app-version" content="25">', '<meta name="app-version" content="26">')
h += '''<style>body{font-variant-numeric:tabular-nums;-webkit-font-smoothing:antialiased}
.card{border-radius:20px;padding:18px;box-shadow:0 1px 2px rgba(0,0,0,.05),0 8px 24px rgba(0,0,0,.06)}.card>b:first-child{font-size:17px;letter-spacing:-.01em}
.btn{min-height:44px;transition:transform .15s,filter .15s,background .2s}.hd .btn{min-height:36px}.btn:active,#tlr button:active,#k4 .mg button:active{transform:scale(.95);filter:brightness(.95)}
input:not([type=checkbox]):not([type=radio]):not([type=hidden]),select{min-height:44px;transition:box-shadow .2s}input:focus,select:focus{outline:0;box-shadow:0 0 0 3px color-mix(in srgb,var(--bl) 35%,transparent)}
#tlr button,#k4 .mg button{transition:transform .12s,background .2s}
.it{padding:14px 0;animation:up .35s both}.tg>div{border:0;background:color-mix(in srgb,var(--tx) 4%,transparent)}.tg b{font-size:16px}#pos p b{font-size:20px}
main>section:not([hidden]) .card{animation:up .4s cubic-bezier(.2,.8,.2,1) both}main>section:not([hidden]) .card+.card{animation-delay:.06s}
.br i{transform-origin:left;animation:grow .8s cubic-bezier(.2,.8,.2,1) both}.bdg{animation:pop .3s cubic-bezier(.3,1.5,.5,1) both}dialog[open]{animation:up .25s both}dialog::backdrop{backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px)}
@keyframes up{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}@keyframes grow{from{transform:scaleX(0)}}@keyframes pop{from{opacity:0;transform:scale(.7)}}
@media(max-width:430px){.hd{gap:1px!important}.hd .btn{padding-left:4px!important;padding-right:4px!important;min-width:0}#bell b{right:0}}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}</style>
'''
page.write_text(h, encoding='utf-8', newline='')
