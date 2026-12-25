import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(a, b):
    global h
    assert h.count(a) == 1, f'{a}: {h.count(a)}'
    h = h.replace(a, b)
# 3, 11: bez znacznikow 0 i 3
rep("['wszystkie','Moja strategia','Najwyższa trafność','Najwięcej zarobku','Najbezpieczniejsza','Najlepsza matematycznie','Automatyczna pod Ciebie'].map((n,i)=>s('m'+(i||''),'Znacznik: '+n,[['0','Świeca 0'],['3','Świeca 3']],c['m'+(i||'')])).join('')", "''")
rep("${c&&c.m?`<i>${c.m}</i>`:''}", "")
rep('${c.m?` <span class="bd v-gold">świeca ${c.m}</span>`:\'\'}', "")
rep(",m:i%8<4?'0':'3'", "")
# 12: pelne godziny
rep("<span>${mm==='00'?hh+':00':':30'}</span>", "<span>${+hh}:${mm}</span>")
# 6: strategia nie zalezy od pieniedzy ani ceny kontraktu
rep("F=cf.so&&cf.val?cf.cost*cf.so/100/cf.val*cf.step:0,SL=F?Math.min(r.sl*M||F,F):r.sl*M,", "SL=r.sl*M,")
rep("const r=x.v/(f.step||1)*f.val*Math.max(min,Math.floor((re?E:C)*pct/100/f.cost));", "const N=Math.max(min,Math.floor((re?E:C)*pct/100/f.cost)),r=Math.max(x.v/(f.step||1)*f.val*N,f.so?-f.cost*f.so/100*N:-1e18);")
# 2: progi w % kwoty zainwestowanej w kontrakt
rep("const mine=", "const ret=p=>p/(ng.cf.step||1)*ng.cf.val/ng.cf.cost*100;const mine=")
rep("(!o.dd||ng.money(a.x.old.dd)<=o.dd)&&(!o.min||ng.money(a.x.old.s)>=o.min)", "(!o.dd||!ng.cf.cost||ret(a.x.old.dd)<=o.dd)&&(!o.min||!ng.cf.cost||ret(a.x.old.s)>=o.min)")
rep("Największe obsunięcie zł (0 = dowolne)", "Największe obsunięcie, % kwoty zainwestowanej (0 = dowolne)")
rep("Minimalny zysk zł (0 = dowolny)", "Minimalny zysk, % kwoty zainwestowanej (0 = dowolny)")
# 7: nowe lub poprawione dane zawsze przeliczaja strategie
rep("k=A.length+(A.at(-1)?.t||'')+JSON.stringify(ng.cf);", "k=A.length+(A.at(-1)?.t||'')+A.reduce((s,x)=>s+x.o+x.h*3+x.l*7+x.c*13,0)+JSON.stringify(ng.cf);")
# 14: czy jakosc sie zmienila
rep("function results(){const[A]=data()", "const trend=(o,n)=>{if(o.n<10||n.n<10)return'za mało danych';const a=o.s/o.n,d=n.s/n.n-a;return Math.abs(d)<=Math.abs(a)*.25?'bez zmian':d>0?'wzrosła ▲':'spadła ▼'};window.ngTrend=trend;\nfunction results(){const[A]=data()")
rep("</div>${U.chips(null,st,k)}", "</div><div class=\"sm\">Jakość ostatnio: <b>${trend(o,n)}</b></div>${U.chips(null,st,k)}")
rep("· Short odwrotnie</div>", "· Short odwrotnie</div><div class=\"sm\">Jakość ostatnio: <b>${ngTrend(x.old,x.neu)}</b></div>")
# 16
rep("toast('Plik wczytany. Sprawdź i kliknij „Dodaj świece”.')", "q('#hadd').click()")
rep('content="29"', 'content="30"')
h = h.replace('</style>', '\n#gb [data-b=m0],#gb [data-b=m3],[data-m0],[data-m3]{display:none!important}\n</style>', 1)
# 16 i 1
i = h.rindex('</script>')
h = h[:i] + '''try{(()=>{const q=s=>document.querySelector(s),d=q('#hx').closest('details'),imp=[...d.querySelectorAll('button')].find(b=>b.textContent==='Wczytaj plik CSV');
d.before(imp,imp.nextElementSibling);d.style.display='none';
if(sessionStorage.getItem('ng-mode')!=='demo')return;
const b=document.createElement('button'),t='Resetuj dane demo';b.type='button';b.className='btn s d';b.textContent=t;q('#dm').parentNode.append(b);
b.onclick=()=>arm(b,t,()=>{Object.keys(localStorage).filter(k=>k===K||k.startsWith(K+'-')).forEach(k=>localStorage.removeItem(k));db.hc=[];idbSet('hc'+K.slice(14),[]).then(()=>location.reload())})})()}catch(e){console.error(e)}
''' + h[i:]
page.write_text(h, encoding='utf-8', newline='')
