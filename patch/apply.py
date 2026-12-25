import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
assert h.count('content="27"') == 1
h = h.replace('content="27"', 'content="28"').replace('</style>', '\n#str#str>#sim{display:block!important}#sim>b{display:block}#sim input,#sim select{width:100%;margin:4px 0 8px}\n</style>', 1)
js = r'''try{(()=>{
const q=s=>document.querySelector(s),c=document.createElement('div');c.id='sim';c.className='card';q('#str').append(c);
if(sessionStorage.getItem('ng-mode')==='demo'&&!ng.cf.cost){Object.assign(ng.cf,{cost:500,min:1,so:50,cap:10000});localStorage.setItem(K+'-c',JSON.stringify(ng.cf))}
let sel=0,cap=0,pct=20;
const z=v=>Math.round(v).toLocaleString('pl-PL')+' zł',s=v=>(v>0?'+':'')+z(v);
function sim(T,C,re){const f=ng.cf,min=f.min||1;let E=C,D=0,W=0,n=0,P=0,top=0,dd=0;
for(const x of T){const r=x.v/(f.step||1)*f.val*Math.max(min,Math.floor((re?E:C)*pct/100/f.cost));E+=r;P+=r;top=Math.max(top,P);dd=Math.max(dd,top-P);
if(!re){if(E>C)W+=E-C;else if(E<C){D+=C-E;n++}E=C}else if(E<min*f.cost){D+=C-E;E=C;n++}}
return{net:re?E-C-D:W-D,E,D,W,n,dd,roi:((re?E-C-D:W-D)/(C+D)*100).toFixed(1)}}
function draw(){const S=ngPicks()[1].filter(p=>p[1]),a=S[sel]||S[0],f=ng.cf,C=cap||f.cap,T=[...a[1].m].sort((x,y)=>x.t<y.t?-1:1);
let h=`<b>Symulacja kapitału</b><label>Strategia</label><select data-k="sel">${S.map((p,i)=>`<option value="${i}"${i==sel?' selected':''}>${p[0]}</option>`).join('')}</select><label>Stała kwota na inwestycje (zł)</label><input type="number" min="0" data-k="cap" value="${C||''}"><label>Część kwoty w jednej transakcji (%)</label><input type="number" min="1" max="100" data-k="pct" value="${pct}">`;
if(!f.cost||!f.val||!C)h+='<p class="mu">Uzupełnij kwotę, a w „Dane” koszt kontraktu i stawkę.</p>';
else if(C<(f.min||1)*f.cost)h+=`<p class="neg">Za mała kwota: minimum to ${z((f.min||1)*f.cost)}.</p>`;
else if(!T.length)h+='<p class="mu">Ta strategia nie ma jeszcze transakcji.</p>';
else{const A=sim(T,C,true),B=sim(T,C,false),U=ngUI,m=Math.max(Math.abs(A.net),Math.abs(B.net))||1;
const box=(t,x,l,v)=>`<div class="it"><div class="hdr"><b>${t}</b><b class="${x.net<0?'neg':'pos'}">${s(x.net)}</b></div><div class="br ${x.net<0?'r':''}"><i style="width:${Math.abs(x.net)/m*100}%"></i></div>${U.tiles([[l,v],['Dopłaty razem',`${z(x.D)} (${x.n}×)`],['Zwrot z wpłat',x.roi+'%'],['Największy spadek',z(x.dd)]])}</div>`;
h+=box('Reinwestowanie',A,'Stan konta na końcu',z(A.E))+box('Stała kwota, zyski wypłacane',B,'Wypłacone',z(B.W));
const w=A.net>B.net?'Reinwestowanie':'Stała kwota z wypłatami';
h+=`<p><b>${A.net<0&&B.net<0?'Oba sposoby kończą na minusie. Mniej traci':'Bardziej opłacalne'}: ${w}</b> (różnica ${z(Math.abs(A.net-B.net))}).</p><p class="mu sm">Transakcje z historii: ${T.length}, po kosztach. Większy zysk zwykle oznacza też większy spadek. To nie jest prognoza.</p>`}
c.innerHTML=h}
c.onchange=e=>{const k=e.target.dataset.k,v=+e.target.value;if(k==='sel')sel=v;if(k==='cap')cap=v;if(k==='pct')pct=Math.min(100,Math.max(1,v||20));draw()};
const go=()=>{if(q('#nav .on').dataset.t==='str')draw()};q('#nav').addEventListener('click',()=>setTimeout(go,80));setTimeout(go,2000);
})()}catch(e){console.error(e)}
'''
i = h.rindex('</script>')
page.write_text(h[:i] + js + h[i:], encoding='utf-8', newline='')
