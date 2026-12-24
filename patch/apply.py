import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(old, new):
    global h
    assert h.count(old) == 1, f'{old}: {h.count(old)}'
    h = h.replace(old, new)
def cut(a, b, new):
    global h
    i = h.index(a); h = h[:i] + new + h[h.index(b, i):]
cut("function results(){", "sec.oninput=", """function stat(T,A){const c=A.length?A[Math.floor(A.length*.7)].t:'',M=[...(T.m||[])].sort((a,b)=>a.t<b.t?-1:1);
const f=L=>{let s=0,q=0,p=0,dd=0,w=0,l=0,nw=0;for(const{v}of L){s+=v;q+=v*v;p=Math.max(p,s);dd=Math.max(dd,p-s);if(v>0){w+=v;nw++}else l-=v}const n=L.length,m=s/n,d=Math.sqrt((q/n-m*m)*n/(n-1));return{n,s,dd,hit:nw/n,aw:nw?w/nw:0,al:n>nw?l/(n-nw):0,pf:l?(w/l).toFixed(2):'brak strat',t:d>0?m/(d/Math.sqrt(n)):0}};
const all=f(M),old=f(M.filter(x=>x.t<c)),neu=f(M.filter(x=>x.t>=c));
return{all,old,neu,v:old.n<10||neu.n<10?'za mało danych':old.s<=0||neu.s<=0?'nie potwierdza się':all.t<2.6?'niepewna, może być przypadek':'potwierdza się'}}
function results(){const[A]=data(),z=v=>money(v)+' zł';['L','S'].forEach(k=>{const{all:a,old:o,neu:n,v}=stat(run(A,k),A);q('#sr'+k).innerHTML=`<p><b class="${a.s<0?'neg':'pos'}">Wynik: ${+a.s.toFixed(3)} pkt (${z(a.s)})</b><br>Transakcje: ${a.n} · trafność: ${a.n<10?'za mało danych':Math.round(a.hit*100)+'%'}<br>Największe obsunięcie: ${z(a.dd)}<br>Średni zysk: ${z(a.aw)} · średnia strata: ${z(a.al)}<br>Profit factor: ${a.n?a.pf:'–'}<br>Starsze dane: ${z(o.s)} (${o.n}) · nowsze: ${z(n.s)} (${n.n})<br><b>Ocena: ${v}</b></p>`})}
""")
rep("window.ng={data,run,st,cf,money}", "window.ng={data,run,st,cf,money,stat:(T,A)=>stat(T,A)}")
cut("'<p><b>Porównanie strategii</b></p>'", "card.onchange", """'<p><b>Porównanie strategii</b></p><p class="mu sm">Kolejność według starszych danych (70%). Nowsze (30%) służą do sprawdzenia.</p>'+all.map(a=>({...a,x:ng.stat({m:a.T},A)})).sort((a,b)=>b.x.old.s-a.x.old.s).map(a=>`<div class="rw"><span>${a.n}<br><small class="mu">starsze ${f(a.x.old.s)} · nowsze ${f(a.x.neu.s)}<br>Transakcje: ${a.T.length} · obsunięcie ${ng.money(a.x.all.dd)} zł · PF ${a.T.length?a.x.all.pf:'–'}<br><b>${a.x.v}</b></small></span><b class="${cl(a.s)}">${f(a.s)}</b></div>`).join('')}
""")
rep("out.innerHTML=best?", "out.innerHTML=best&&Math.abs(best.p-50)<98/Math.sqrt(best.n)?`<p><b>Brak przewagi</b></p><p class=\"mu sm\">Szanse są zbyt bliskie 50/50 jak na ${best.n} przypadków.</p>`:best?")
rep('<meta name="app-version" content="18">', '<meta name="app-version" content="19">')
page.write_text(h, encoding='utf-8', newline='')
