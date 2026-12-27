import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(a, b):
    global h
    assert h.count(a) == 1, f'{a}: {h.count(a)}'
    h = h.replace(a, b)
rep('content="36"', 'content="37"')
# 1: jeden silnik i jedna pozycja naraz (Long i Short razem)
i = h.index('function run(A,k,S=st){'); a = h.index('function atr(A,i){', i); r1 = h.index('function run1(A,k,S){', a); j = h.index('window.ng={data,run,st', r1)
atr = h[a:r1]
new = """let lastA=null,lastKey='',last=null;
const conv=r=>({color:['',  'g','r'][r.c]||null,count:r.cn,ema:['', 'above','below'][r.e]||null,emaN:r.en,wr:['', 'below','above'][r.w]||null,wrAt:r.wn,band:['', 'lower','upper'][r.b]||null,bandN:r.bn,sub:['', 'g','r'][r.v]||null,bars:r.x,tp:r.tp,sl:r.sl,unit:['pkt','pct','range'][r.u||0],opposite:!!r.o});
function run(A,k,S=st){const T=[];T.m=[];if(!window.NG)return T;
const costs={spreadPct:cf.sp||0,nightLong:cf.nl||0,nightShort:cf.ns||0,forcedPct:0},key=JSON.stringify([S.L,S.S,costs]);
if(A!==lastA||key!==lastKey){last=NG.backtest(A,{long:conv(S.L),short:conv(S.S)},costs,isClosed);lastA=A;lastKey=key}
const d=k==='L'?1:-1;for(const t of last.trades)if(t.side===d){T.push(t.points);T.m.push({t:t.entryT,x:t.exitT,v:t.points,k})}
const o=last.open;if(o&&o.side===d)T.o={k,p:o.entry,t:o.entryT,SL:o.sl,TP:o.tp};return T}
"""
h = h[:i] + new + atr + h[j:]
rep("po kosztach</div>", "po kosztach, jedna pozycja naraz</div>")
# 2: jedna regula oceny, tylko nowsze dane
rep("all.t<2.6?", "neu.t<2.6?")
# 3: wzorce z oplata za noc
rep("Wzorce.search(A,{spreadPct:ng.cf.sp||0})", "Wzorce.search(A,{spreadPct:ng.cf.sp||0,nightLong:ng.cf.nl||0,nightShort:ng.cf.ns||0})")
rep("function search(candles, { spreadPct = 0 } = {}) {", "function search(candles, { spreadPct = 0, nightLong = 0, nightShort = 0 } = {}) {")
rep("(c[a].t < cut ? train : test).push(p.side * (x - c[a].o) - spreadPct / 100 * c[a].o);", "const nights = Math.round((Date.parse(c[b].t.slice(0, 10)) - Date.parse(c[a].t.slice(0, 10))) / 864e5);\n        (c[a].t < cut ? train : test).push(p.side * (x - c[a].o) - spreadPct / 100 * c[a].o - (p.side > 0 ? nightLong : nightShort) * nights);")
page.write_text(h, encoding='utf-8', newline='')
