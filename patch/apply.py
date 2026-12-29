import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(a, b):
    global h
    assert h.count(a) == 1, f'{a}: {h.count(a)}'
    h = h.replace(a, b)
rep('content="41"', 'content="42"')
# 5: poslizg przy wejsciu, a przy stop lossie drugi raz
rep("const costs={spread:cf.sp||0,", "const costs={slip:cf.slip||0,spread:cf.sp||0,")
rep("const cost = (costs.spread || 0) +", "const cost = (costs.spread || 0) + (costs.slip || 0) * (reason === 'stop loss' ? 2 : 1) +")
rep("Wzorce.search(A,{spread:ng.cf.sp||0,", "Wzorce.search(A,{spread:(ng.cf.sp||0)+(ng.cf.slip||0),")
rep("-f.sp-ngNight(", "-f.sp-(f.slip||0)-ngNight(")
rep("Spread ${n(f.sp)},", "Spread ${n(f.sp)}, poślizg ${n(f.slip)},")
h = h.replace('</style>', '\n#str#str[data-v="2"]>#mcq{display:block!important}#mcq select{width:100%;margin:8px 0}#mcq svg{display:block;width:100%;height:auto;margin:6px 0}\n</style>', 1)
k = h.rindex('</script>')
h = h[:k] + r'''try{(()=>{const q=s=>document.querySelector(s);
q('#cfg').insertAdjacentHTML('beforeend',`<label>Poślizg (przesunięcie ceny, np. 0,001)</label><input type="text" inputmode="decimal" data-k="slip" value="${String(ng.cf.slip||0).replace('.',',')}">`);
// 3, 18: krzywa kapitalu i Monte Carlo
const c=document.createElement('div');c.className='card';c.id='mcq';q('#str').append(c);let sel=0;
function draw(){const S=ngPicks()[1].filter(p=>p[1]),a=(S[sel]||S[0])[1],T=[...a.m].sort((x,y)=>x.t<y.t?-1:1),v=T.map(t=>ng.money(t.v)),z=x=>Math.round(x).toLocaleString('pl-PL')+' zł',d=t=>t.slice(0,10).split('-').reverse().join('.');
let h=`<b>Krzywa kapitału i Monte Carlo</b><select aria-label="Strategia">${S.map((p,i)=>`<option value="${i}"${i==sel?' selected':''}>${p[0]}</option>`).join('')}</select>`;
if(v.length<20){c.innerHTML=h+'<p class="mu">Potrzeba co najmniej 20 transakcji.</p>';return}
let acc=0,top=0;const eq=[0],dd=[0];for(const x of v){acc+=x;top=Math.max(top,acc);eq.push(acc);dd.push(top-acc)}
const hi=Math.max(...eq,1),lo=Math.min(...eq,0),maxDD=Math.max(...dd),X=i=>i/(eq.length-1)*340,Y=x=>6+(hi-x)/(hi-lo)*108;
h+=`<p class="sm">Wynik: <b class="${acc<0?'neg':'pos'}">${z(acc)}</b></p><svg viewBox="0 0 340 120" role="img" aria-label="Krzywa kapitału"><line x1="0" x2="340" y1="${Y(0)}" y2="${Y(0)}" stroke="var(--ln)"/><polyline fill="none" stroke="var(--bl)" stroke-width="2" points="${eq.map((x,i)=>X(i)+','+Y(x)).join(' ')}"/></svg><p class="sm">Obsunięcie (największe ${z(maxDD)})</p><svg viewBox="0 0 340 50" role="img" aria-label="Obsunięcie"><path fill="var(--r)" opacity=".55" d="M0 0 ${dd.map((x,i)=>'L'+X(i)+' '+x/(maxDD||1)*48).join(' ')} L340 0Z"/></svg><p class="mu sm">${d(T[0].t)} do ${d(T.at(-1).t)}, transakcje: ${v.length}</p>`;
let r=7;const rnd=()=>(r=r*48271%2147483647)/2147483647,D=[],E=[];
for(let k=0;k<1000;k++){let s=0,p=0,m=0;for(let i=0;i<v.length;i++){s+=v[rnd()*v.length|0];if(s>p)p=s;if(p-s>m)m=p-s}D.push(m);E.push(s)}
D.sort((x,y)=>x-y);E.sort((x,y)=>x-y);
h+=ngUI.tiles([['Typowe obsunięcie',z(D[500])],['Złe (1 na 20)',z(D[950])],['Słaby wynik (1 na 20)',z(E[50])],['Szansa na minus',Math.round(E.filter(x=>x<0).length/10)+'%']]);
c.innerHTML=h+'<p class="mu sm">Monte Carlo: 1000 razy losuje kolejność i zestaw Twoich transakcji. Zakłada, że przyszłe będą podobne do przeszłych, więc ryzyko może być większe.</p>'}
c.onchange=e=>{sel=+e.target.value;draw()};
document.addEventListener('click',e=>{if(e.target.closest('#sseg,#nav'))setTimeout(()=>{if(q('#str').dataset.v==='2'&&!q('#str').hidden)draw()},70)})})()}catch(e){console.error(e)}
''' + h[k:]
page.write_text(h, encoding='utf-8', newline='')
