import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(a, b):
    global h
    assert h.count(a) == 1, f'{a}: {h.count(a)}'
    h = h.replace(a, b)
rep('content="34"', 'content="35"')
# 1: przy NIE BRAC kwota 0
rep("['Ile wydać',window.ngSize?ngSize(a.x.v).t:'–']", "['Ile wydać',w==='NIE BRAĆ'?'0 zł':window.ngSize?ngSize(a.x.v).t:'–']")
rep("s=ngSize(a[1].x.v);", "s=['L','S'].some(k=>ng.now(ng.data()[0],k,a[1].S[k]))?ngSize(a[1].x.v):{n:0,t:'0 zł (brak sygnału)'};")
# 2: weekend pokazuje ostatnie swiece
rep("const now=()=>Math.floor(Date.now()/18e5)*18e5;", "const now=()=>{const s=Math.floor(Date.now()/18e5)*18e5,L=db.hc[db.hc.length-1];return L&&isClosed(fl(s))?Date.parse(L.t):s};")
rep("i?t.slice(11):'teraz '+t.slice(11)", "i?t.slice(11):(isClosed(fl(Date.now()))?'ostatnia ':'teraz ')+t.slice(11)")
# 4: czego dotyczy kwota
rep('</span><b class="${a.s<0?\'neg\':\'pos\'}">${z(a.s)}</b></div>', '</span><b class="${a.s<0?\'neg\':\'pos\'}">${z(a.s)}</b></div><div class="sm mu">Tylko ${k===\'L\'?\'Long\':\'Short\'}, kontrakty: ${cf.min||cf.qty||1}, po kosztach</div>')
rep("['Od '+dt(A[0].t).slice(0,10),", "['Long i Short, kontrakty: '+(ng.cf.min||ng.cf.qty||1)+', od '+dt(A[0].t).slice(0,10),")
rep('${ngDesc(a.S)}<div class="sm">Jakość', '<div class="sm mu">Kwoty: Long i Short razem, kontrakty: ${ng.cf.min||ng.cf.qty||1}</div>${ngDesc(a.S)}<div class="sm">Jakość')
rep("<b>Kalendarz transakcji</b>", "<b>Kalendarz transakcji (Long i Short)</b>")
# 3: liczby po polsku
rep("const t=e.textContent;if(by==='w')", "const t=e.textContent.replace(/\\u00a0/g,'').replace(/,(\\d)/g,'.$1');if(by==='w')")
k = h.rindex('</script>')
h = h[:k] + r'''try{(()=>{const main=document.querySelector('main'),re=/(\d+)(?:\.(\d+))?(?=[ \u00a0]?(?:zł|%))/g;
const fix=()=>{const w=document.createTreeWalker(main,NodeFilter.SHOW_TEXT);for(let n;n=w.nextNode();){const v=n.nodeValue.replace(re,(m,i,d)=>i.replace(/\B(?=(\d{3})+$)/g,'\u00a0')+(d?','+(d+'0').slice(0,2):''));if(v!==n.nodeValue)n.nodeValue=v}};
new MutationObserver(fix).observe(main,{childList:true,subtree:true});fix();
setTimeout(()=>{const d=document.querySelector('#gd'),L=db.hc[db.hc.length-1];if(L&&!db.hc.some(c=>c.t.startsWith(d.value))){d.value=L.t.slice(0,10);drawDay()}},2200)})()}catch(e){console.error(e)}
''' + h[k:]
page.write_text(h, encoding='utf-8', newline='')
