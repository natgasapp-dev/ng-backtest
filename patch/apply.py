import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(a, b):
    global h
    assert h.count(a) == 1, f'{a}: {h.count(a)}'
    h = h.replace(a, b)
rep('content="43"', 'content="44"')
# 14: notatka i zgodnosc z sygnalem w dzienniku
rep("P.push({d:+d.d,p:L.c,t:Date.now(),n:sel,q:n});", "const S=ngPicks()[1].find(p=>p[1]&&p[0]===sel)||ngPicks()[1][0];P.push({d:+d.d,p:L.c,t:Date.now(),n:sel,q:n,sg:ng.now(ng.data()[0],+d.d>0?'L':'S',S[1].S[+d.d>0?'L':'S']),note:c.querySelector('[data-note]').value});")
rep('value="${s.n||f.min||1}"><div class="bar">', 'value="${s.n||f.min||1}"><label>Dlaczego wchodzisz (notatka)</label><input data-note maxlength="200"><div class="bar">')
rep('${D.map(x=>`<div class="it sm">', '<p class="sm">Zgodne z sygnałem: ${z(D.filter(x=>x.sg).reduce((s,x)=>s+x.v,0))} · bez sygnału: ${z(D.filter(x=>x.sg===false).reduce((s,x)=>s+x.v,0))}</p>${D.map((x,i)=>`<div class="it sm">')
rep('<br><b class="${x.v<0?\'neg\':\'pos\'}">${z(x.v)}</b></div>`).join(\'\')}</details>', '<br><b class="${x.v<0?\'neg\':\'pos\'}">${z(x.v)}</b>${x.sg==null?\'\':x.sg?\' · ✓ zgodnie z sygnałem\':\' · ✗ bez sygnału\'}<input data-jn="${i}" maxlength="200" aria-label="Notatka" placeholder="Notatka" value="${String(x.note||\'\').replace(/&/g,\'&amp;\').replace(/"/g,\'&quot;\').replace(/</g,\'&lt;\')}"></div>`).join(\'\')}</details>')
rep("if('st'in t.dataset){", "if('jn'in t.dataset){const D=J('-j',[]);D[+t.dataset.jn].note=t.value;put('-j',D)}if('st'in t.dataset){")
# 11: wzorzec jako strategia
rep("r.found.map(f=>{const p=f.p,", "r.found.map((f,fi)=>{const p=f.p,")
rep("<b>${E[p.steps[done]].name}</b></div>`}</div>`", "<b>${E[p.steps[done]].name}</b></div>`}<button type=\"button\" class=\"btn s\" data-save=\"${fi}\">Zapisz jako strategię</button></div>`")
rep('out.innerHTML=`<p class="sm">Sprawdzono', 'window.ngFound=r.found;out.innerHTML=`<p class="sm">Sprawdzono')
rep("const add=(id,txt)=>{const L=J(N,[]);", "const add=window.ngNotify=(id,txt)=>{const L=J(N,[]);")
rep("S=P.filter(p=>p[1]),a=(S[sel]||S[0])[1];if(A.length<2)", "S=P.filter(p=>p[1]).concat(window.ngPat?ngPat():[]),a=(S[sel]||S[0])[1];if(A.length<2)")
k = h.rindex('</script>')
h = h[:k] + r'''try{(()=>{const q=s=>document.querySelector(s),get=()=>{try{return JSON.parse(localStorage.getItem(K+'-w'))||[]}catch(_){return[]}},put=v=>localStorage.setItem(K+'-w',JSON.stringify(v));
function test(p){const A=ng.data()[0],m=[],f=ng.cf;let now=false,wait='';if(!A.length)return{m,now,wait};
for(const c of NG.segments(A,isClosed)){const E=Wzorce.events(c),n=c.length,S=Wzorce.signals(E,p,n);let free=0;
for(const i of S){const a=i+1;if(i<free||a>=n)continue;let b=a+p.bars-1,x;if(p.bars){if(b>=n)continue;x=c[b].c}else{const r=NG.range(c,i),sl=c[a].o-p.side*p.sl*r,tp=c[a].o+p.side*p.tp*r;for(b=a;b<n;b++){const y=c[b];if(p.side>0?y.l<=sl:y.h>=sl){x=sl;break}if(p.side>0?y.h>=tp:y.l<=tp){x=tp;break}}if(x===undefined)continue}
const nights=Math.round((Date.parse(c[b].t.slice(0,10))-Date.parse(c[a].t.slice(0,10)))/864e5);m.push({t:c[a].t,x:c[b].t,k:p.side>0?'L':'S',v:p.side*(x-c[a].o)-(f.sp||0)-(f.slip||0)-ngNight(p.side>0?f.nl:f.ns)*nights});free=b}
if(c.at(-1)===A.at(-1)){now=S.at(-1)===n-1;let done=0;for(let k=1;k<p.steps.length;k++)if(Wzorce.signals(E,{...p,steps:p.steps.slice(0,k)},n).at(-1)>=n-p.gap)done=k;wait=E[p.steps[done]].name}}
return{m,now,wait}}
window.ngPat=()=>get().map((w,i)=>['Wzorzec '+(i+1),{...test(w.p),T:[]}]);
const c=document.createElement('div');c.className='card';c.id='pat';q('#today').append(c);
function draw(){const W=get();c.hidden=!W.length;if(!W.length)return;
c.innerHTML='<b>Zapisane wzorce</b>'+W.map((w,i)=>{const r=test(w.p),ok=w.v==='potwierdza się',s=r.m.reduce((z,t)=>z+t.v,0),d=w.p.side>0?'▲ Long':'▼ Short';
if(r.now&&window.ngNotify)ngNotify('w'+i+ng.data()[0].at(-1).t,(ok?'BRAĆ':'OSTROŻNIE')+' '+d+', wzorzec '+(i+1));
return`<div class="it sm"><div class="hdr"><b>Wzorzec ${i+1} · ${d}</b><span class="bdg ${r.now?ok?'g':'a':'r'}">${r.now?ok?'BRAĆ':'OSTROŻNIE':'NIE BRAĆ'}</span></div>${w.text}<br>${r.now?'Sygnał jest teraz.':'Czekamy na: <b>'+r.wait+'</b>'}<br>Historia: ${r.m.length} transakcji, <b class="${s<0?'neg':'pos'}">${ng.money(s)} zł</b><br><button type="button" class="btn s" data-del="${i}">Usuń</button></div>`}).join('')}
c.onclick=e=>{const i=e.target.dataset.del;if(i==null)return;const W=get();W.splice(+i,1);put(W);draw()};
q('#str').addEventListener('click',e=>{const i=e.target.dataset.save;if(i==null)return;const f=window.ngFound[+i],W=get();if(W.some(w=>JSON.stringify(w.p)===JSON.stringify(f.p)))return toast('Ten wzorzec jest już zapisany.');W.push({p:f.p,text:f.text,v:f.verdict});put(W);toast('Zapisano. Zobaczysz go w „Aktualnej” i na wykresie.')});
setTimeout(draw,2100);q('#nav').addEventListener('click',()=>setTimeout(draw,90))})()}catch(e){console.error(e)}
''' + h[k:]
h = h.replace('</style>', '\n#pos input[data-jn]{margin-top:6px}\n</style>', 1)
page.write_text(h, encoding='utf-8', newline='')
