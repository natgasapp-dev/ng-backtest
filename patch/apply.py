import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(old, new):
    global h
    assert h.count(old) == 1, f'{old}: {h.count(old)}'
    h = h.replace(old, new)
a = h.index('function demo2')
h = h[:a] + h[h.index('drawCl();drawDay();drawHC();', a):]
assert 'demo2' not in h
rep("function curve(a,b){", "function curve(a,b,d0='',d1=''){")
rep('return`<svg viewBox="0 0 ${W} ${H}" style="width:100%;height:auto">', 'return`<div class="mu sm">maks. ${+mx.toFixed(2)}</div><svg viewBox="0 0 ${W} ${H}" style="width:100%;height:auto">')
rep('</svg><div class="n"><span style="color:var(--bl)">● Mój system', '</svg><div class="mu sm" style="display:flex;justify-content:space-between"><span>${d0}</span><span>min. ${+mn.toFixed(2)}</span><span>${d1}</span></div><div class="n"><span style="color:var(--bl)">● Mój system')
rep("curve(A,B):''", "curve(A,B,...(d=>[d[0],d[d.length-1]].map(v=>v?v.slice(0,10).split('-').reverse().join('.'):''))(base.filter(e=>net(e)!=null&&e.dt).map(e=>e.dt).sort())):''")
rep("${pc(rs.h,rs.n)}", "${rs.n&&rs.n<10?`za mało danych (n=${rs.n})`:pc(rs.h,rs.n)}")
rep("${pc(b.th,b.tn)}${b.tn<10?' ⚠':''}", "${b.tn<10?`za mało danych (n=${b.tn})`:pc(b.th,b.tn)}")
rep("${b.tn?Math.round(b.th/b.tn*100)+'% na nowszych (n='+b.tn+')':'brak testu'}${b.tn<10?' ⚠':''}", "${b.tn<10?'za mało danych (n='+b.tn+')':Math.round(b.th/b.tn*100)+'% na nowszych (n='+b.tn+')'}")
rep(' ⚠ oznacza mniej niż 10 wpisów w teście, więc wynik jest niepewny.', ' Poniżej 10 wpisów w teście nie pokazuję procentu.')
rep('Brak historii świec. Dodaj ją w Historii.</p>', 'Brak historii świec.</p><button type="button" class="btn s" onclick="document.querySelector(&quot;#nav [data-t=hist]&quot;).click();document.querySelector(&quot;#hs&quot;).closest(&quot;.card&quot;).scrollIntoView()">Dodaj w Historii</button>')
rep('<meta name="app-version" content="9">', '<meta name="app-version" content="10">')
h += '<style>.sk,.sh{min-height:40px;padding:0 14px}.inf{width:40px;height:40px;flex:none}</style>\n'
page.write_text(h, encoding='utf-8', newline='')
