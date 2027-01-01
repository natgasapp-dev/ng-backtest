import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(a, b):
    global h
    assert h.count(a) == 1, f'{a}: {h.count(a)}'
    h = h.replace(a, b)
rep('content="45"', 'content="46"')
rep("window.ngPat=()=>", "window.ngTest=test;window.ngPat=()=>")
h = h.replace('</style>', '''
#str#str[data-v="3"]>#mk{display:block!important}#mk select{width:100%;margin:4px 0 8px}#mr select{width:100%;margin:8px 0}#rep{display:none}
@media print{body>*:not(#rep){display:none!important}#rep{display:block!important;color:#000;background:#fff;font-size:12px}#rep table{width:100%;border-collapse:collapse}#rep td,#rep th{border-bottom:1px solid #ccc;padding:4px;text-align:left}}
</style>''', 1)
k = h.rindex('</script>')
h = h[:k] + r'''try{(()=>{const q=s=>document.querySelector(s),mk=(id,at)=>{const d=document.createElement('div');d.className='card';d.id=id;q(at).append(d);return d};
// 12: kreator wzorca
const c=mk('mk','#str'),st={side:1,gap:3,bars:6,not:'',steps:['','','','','']};let names=null,res=null;
const sel=(k,t,list,v)=>`<label>${t}</label><select data-k="${k}">${list.map(([a,b])=>`<option value="${a}"${String(a)===String(v)?' selected':''}>${b}</option>`).join('')}</select>`;
function draw(){names=names||Wzorce.events(ng.data()[0].slice(-40)).map(e=>e.name);const ev=names.map((n,i)=>[i,n]),n=Math.min(5,st.steps.filter(x=>x!=='').length+1);
c.innerHTML='<b>Kreator wzorca</b><p class="mu sm">Ułóż, co ma się stać po kolei. Wejście na otwarciu świecy po ostatnim kroku.</p>'+sel('side','Kierunek',[[1,'▲ Long'],[-1,'▼ Short']],st.side)+st.steps.slice(0,n).map((v,i)=>sel('s'+i,i?'Potem':'Najpierw',[['','wybierz'],...ev],v)).join('')+sel('gap','Każdy następny krok najwyżej po (świec)',[1,3,10,30].map(x=>[x,x]),st.gap)+sel('not','Po drodze nie może być',[['','bez zakazu'],...ev],st.not)+sel('bars','Wyjście po (świec)',[3,6,12,24].map(x=>[x,x]),st.bars)+'<div class="bar"><button type="button" class="btn" data-a="run">Sprawdź</button></div>'+(res?res.html:'')}
function run(){const steps=st.steps.filter(x=>x!=='').map(Number);if(!steps.length)return toast('Wybierz pierwszy krok.');
const p={steps,gap:+st.gap,not:st.not===''?null:+st.not,side:+st.side,bars:+st.bars},r=ng.data()[0].length?ngTest(p):{m:[]},A=ng.data()[0],cut=A.length?A[Math.floor(A.length*.6)].t:'';
const S=l=>{const v=l.map(t=>t.v),n=v.length,s=v.reduce((a,b)=>a+b,0),m=s/n,d=Math.sqrt(v.reduce((a,b)=>a+(b-m)**2,0)/(n-1));return{n,s,w:v.filter(x=>x>0).length/n,t:d>0?m/(d/Math.sqrt(n)):0}},a=S(r.m),o=S(r.m.filter(t=>t.t<cut)),w=S(r.m.filter(t=>t.t>=cut));
const ver=w.n<10?'za mało danych':o.s<=0||w.s<=0?'nie potwierdza się':w.t<2.5?'niepewna, może być przypadek':'potwierdza się';
const text=steps.map(i=>names[i]).join(` → (do ${p.gap} świec) `)+(p.not===null?'':`, po drodze bez: ${names[p.not]}`);
res={p,text,v:ver,html:`<div class="it sm"><div class="hdr"><span class="bdg ${ver==='potwierdza się'?'g':ver.startsWith('niepewna')?'a':'r'}">${ver}</span><b class="${a.s<0?'neg':'pos'}">${ng.money(a.s)} zł</b></div>Transakcje: ${a.n}${a.n?`, trafność ${Math.round(a.w*100)}%`:''}<br>Starsze: ${ng.money(o.s)} zł · nowsze: ${ng.money(w.s)} zł<p class="mu">Im więcej wariantów sprawdzisz ręcznie, tym łatwiej trafić na przypadkowo dobry.</p><button type="button" class="btn s" data-a="save">Zapisz jako strategię</button></div>`};draw()}
c.onchange=e=>{const k=e.target.dataset.k;if(k[0]==='s'&&k!=='side')st.steps[+k[1]]=e.target.value;else st[k]=e.target.value;res=null;draw()};
c.onclick=e=>{const a=e.target.dataset.a;if(a==='run')run();if(a==='save'&&res){let W=[];try{W=JSON.parse(localStorage.getItem(K+'-w'))||[]}catch(_){}W.push({p:res.p,text:res.text,v:res.v});localStorage.setItem(K+'-w',JSON.stringify(W));toast('Zapisano. Zobaczysz go w „Aktualnej”.')}};
// 16: raport miesieczny
const m=mk('mr','#data'),out=document.createElement('div');out.id='rep';document.body.append(out);let mon='';
const key=ms=>NG.fmt(new Date(ms)).slice(0,7),pl=t=>t.slice(0,10).split('-').reverse().join('.'),z=v=>ng.money(v)+' zł',J=()=>{try{return JSON.parse(localStorage.getItem(K+'-j'))||[]}catch(_){return[]}};
function list(){const a=ngPicks()[1][0][1].m,all=[...new Set([...a.map(t=>t.t.slice(0,7)),...J().map(x=>key(x.end)),key(Date.now())])].sort().reverse();mon=mon||all[0];
m.innerHTML=`<b>Raport miesięczny</b><select data-m aria-label="Miesiąc">${all.map(x=>`<option value="${x}"${x===mon?' selected':''}>${x.split('-').reverse().join('.')}</option>`).join('')}</select><div class="bar"><button type="button" class="btn" data-print>Drukuj lub zapisz PDF</button></div><p class="mu sm">W oknie druku wybierz zapis do PDF.</p>`}
function report(){const T=ngPicks()[1][0][1].m.filter(t=>t.t.startsWith(mon)),P=J().filter(x=>key(x.end)===mon),sum=P.reduce((s,x)=>s+x.v,0),win=P.filter(x=>x.v>0).length;
out.innerHTML=`<h1>NG Backtest: raport ${mon.split('-').reverse().join('.')}</h1>${sessionStorage.getItem('ng-mode')==='demo'?'<p><b>DANE DEMO</b></p>':''}<h2>Moje pozycje</h2><p>Zamknięte: ${P.length}, na plusie: ${win}, wynik: <b>${z(sum)}</b></p><table><tr><th>Zamknięcie</th><th>Kierunek</th><th>Strategia</th><th>Wynik</th></tr>${P.map(x=>`<tr><td>${pl(NG.fmt(new Date(x.end)))}</td><td>${x.d>0?'Long':'Short'}</td><td>${x.n}</td><td>${z(x.v)}</td></tr>`).join('')}</table><h2>Moja strategia na historii</h2><p>Transakcje: ${T.length}, na plusie: ${T.filter(t=>t.v>0).length}, wynik: <b>${z(T.reduce((s,t)=>s+t.v,0))}</b></p>`}
m.onchange=e=>{mon=e.target.value};m.onclick=e=>{if('print'in e.target.dataset){report();window.print()}};
q('#nav').addEventListener('click',()=>setTimeout(()=>{if(!q('#data').hidden)list();if(!q('#str').hidden)draw()},100));q('#sseg').addEventListener('click',()=>setTimeout(draw,100));setTimeout(()=>{list();draw()},2300)})()}catch(e){console.error(e)}
''' + h[k:]
page.write_text(h, encoding='utf-8', newline='')
