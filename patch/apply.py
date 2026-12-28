import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(a, b):
    global h
    assert h.count(a) == 1, f'{a}: {h.count(a)}'
    h = h.replace(a, b)
rep('content="39"', 'content="40"')
# wielkosc pozycji: domyslnie 20% i 5%, do zmiany; opcjonalnie od stop lossa
rep("window.ngSize=v=>{", "window.ngSize=(v,sl)=>{")
rep("part=v==='potwierdza się'?.2:v&&v.startsWith('niepewna')?.05:0", "part=v==='potwierdza się'?(f.p1??20)/100:v&&v.startsWith('niepewna')?(f.p2??5)/100:0")
rep("const n=Math.floor(f.cap*part/f.cost);", "const loss=sl&&f.step?sl/f.step*f.val:f.cost*(f.so||100)/100,n=f.mode==1?Math.min(Math.floor(f.cap*(f.risk??1)/100/loss),Math.floor(f.cap/f.cost)):Math.floor(f.cap*part/f.cost),how=f.mode==1?'ryzyko '+(f.risk??1)+'%':+(part*100).toFixed(1)+'% portfela';")
rep("nie brać: ${part*100}% portfela to mniej niż", "nie brać: ${how} to mniej niż")
rep("(${part*100}% portfela)", "(${how})")
rep("window.ngUI={chips,tiles,bar};", "window.ngUI={chips,tiles,bar};window.ngSL=(a,k)=>{const r=a.S[k||'L'],s=db.hc.filter(c=>c.o!=null).slice(-14),p=s.at(-1)?.c||0;return r.sl*(r.u==1?p/100:r.u==2?s.reduce((z,x)=>z+x.h-x.l,0)/s.length:1)};")
rep("window.ngSize?ngSize(a.x.v).t:'–'", "window.ngSize?ngSize(a.x.v,ngSL(a,k)).t:'–'")
rep("badge.startsWith('NIE')?'0 zł':ngSize(a.x.v).t", "badge.startsWith('NIE')?'0 zł':ngSize(a.x.v,sl).t")
rep("?ngSize(a[1].x.v):", "?ngSize(a[1].x.v,ngSL(a[1],'L')):")
rep("['Ile wydać','20% portfela przy „potwierdzona”, 5% przy „niepewna”, inaczej nic.']", "['Ile wydać','domyślnie 20% portfela przy „potwierdzona” i 5% przy „niepewna”. Zmienisz to w „Dane”.']")
# 10: prog dla wzorcow rosnie z liczba sprawdzen na nowszych danych
rep("const found = [], used = new Set();", "const found = [], used = new Set(); let tried = 0;")
rep("r.test.n < 8 || r.test.total <= 0) continue;", "r.test.n < 8) continue;\n    tried++;\n    if (r.test.total <= 0) continue;")
rep("verdict: r.test.t >= 2.5 ?", "verdict: r.test.t >= 2.5 + .5 * Math.log10(tried) ?")
k = h.rindex('</script>')
h = h[:k] + r'''try{(()=>{const f=ng.cf,c=document.createElement('div');c.className='card';c.id='size';
const inp=(k,t,d)=>`<label>${t}</label><input type="number" min="0" max="100" step="any" data-k="${k}" value="${f[k]??d}">`;
const draw=()=>{c.innerHTML=`<b>Wielkość pozycji</b><label>Sposób liczenia</label><select data-k="mode"><option value="0">Procent portfela</option><option value="1"${f.mode==1?' selected':''}>Ryzyko na stop lossie</option></select>`+(f.mode==1?inp('risk','Maks. strata na transakcję (% portfela)',1)+'<p class="mu sm">Bez stop lossa liczy się strata do przymusowego zamknięcia.</p>':inp('p1','% portfela przy „potwierdzona”',20)+inp('p2','% portfela przy „niepewna”',5))};
c.onchange=e=>{const k=e.target.dataset.k;f[k]=Math.max(0,Math.min(100,Number(e.target.value)||0));localStorage.setItem(K+'-c',JSON.stringify(f));draw()};
draw();document.querySelector('#cfg').after(c)})()}catch(e){console.error(e)}
''' + h[k:]
h = h.replace('</style>', '\n#size input,#size select{width:100%;margin:4px 0 8px}\n</style>', 1)
page.write_text(h, encoding='utf-8', newline='')
