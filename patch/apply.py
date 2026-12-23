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
cut("function data(){", "const ema=", """const cf=J(K+'-c',{sp:st.sp||0,nl:st.on||0,ns:st.on||0,step:1,val:1,qty:1}),money=v=>+(v/(cf.step||1)*cf.val*cf.qty).toFixed(2);
function gap(a,b){for(let m=Date.parse(a)+18e5,n=0;m<Date.parse(b);m+=18e5)if(!isClosed(fl(m))||++n>500)return true;return false}window.ngGap=gap;
const tail=A=>{let s=A.length-1;while(s>0&&!gap(A[s-1].t,A[s].t))s--;return A.slice(Math.max(s,0))};
function data(){return[db.hc.filter(c=>c.o!=null),'pkt']}
""")
rep("function run(A,k,S=st){", "function run(A,k,S=st){const T=[];T.m=[];for(let i=1,s=0;i<=A.length;i++)if(i==A.length||gap(A[i-1].t,A[i].t)){const r=run1(A.slice(s,i),k,S);T.push(...r);T.m.push(...(r.m||[]));s=i}return T}\nfunction run1(A,k,S){")
rep("v-=(st.sp||0)+(st.on||0)*Math.round(", "v-=cf.sp+(k==='L'?cf.nl:cf.ns)*Math.round(")
cut("sec.innerHTML='<b>Moja strategia</b>", "['L','S'].map(k=>`<details", "sec.innerHTML='<b>Moja strategia</b>'+")
rep("${inp('pq','Ilość (kontrakty)',qty)}${inp('pv','Kwota za 1 punkt ceny',pp)}", "")
rep("function upd(){if(!q('#sig'))return;const[A,u]=data(),", "function upd(){if(!q('#sig'))return;const[B0,u]=data(),A=tail(B0),")
rep("q('#sig').textContent='Brak świec.'", "q('#sig').textContent='Brak świec z cenami.'")
cut("Wynik netto: ${", "</b>${why", "Wynik netto: ${money(d-cf.sp-(pos.d>0?cf.nl:cf.ns)*Math.round((new Date().setHours(0,0,0,0)-new Date(pos.t).setHours(0,0,0,0))/864e5))} zł")
rep("Wynik: ${+s.toFixed(3)} ${u}", "Wynik: ${+s.toFixed(3)} pkt (${money(s)} zł)")
rep("window.ng={data,run,st}", "window.ng={data,run,st,cf,money}")
rep("const f=v=>(v>0?'+':'')+(+v.toFixed(3))", "const f=v=>(v>0?'+':'')+ng.money(v)+' zł'")
rep("Kalendarz transakcji (${u})", "Kalendarz transakcji")
rep("db.hc.push(i<24?{t,k:c>o?'g':'r',s}:{t,o,h:", "db.hc.push({t,o,h:")
rep("L.t>=fl(now()-216e5))return;", "L.t>=fl(now()-216e5)&&db.hc.every(c=>c.o!=null))return;")
rep("const A=H.map(c=>({k:col(c),s:c.s||''}));", "const A=H.map(c=>({k:col(c),s:c.s||'',t:c.t}));")
rep("if(q.every(", "if(!A.slice(i-L+1,i+1).some((x,j)=>ngGap(A[i-L+j].t,x.t))&&q.every(")
rep('<meta name="app-version" content="16">', '<meta name="app-version" content="17">')
h += '''<style>#cfg input{width:100%;margin:4px 0 8px}#stx :disabled{opacity:.7}</style>
<script>(()=>{
const q=s=>document.querySelector(s),btn=t=>{const b=document.createElement('button');b.type='button';b.className='btn s';b.textContent=t;return b};
const c=document.createElement('div');c.id='cfg';c.className='card';
c.innerHTML='<b>Koszty i pieniądze (dla wszystkich strategii)</b><br>'+[['sp','Spread (pkt ceny)'],['nl','Opłata za noc Long (pkt)'],['ns','Opłata za noc Short (pkt)'],['step','Za przesunięcie ceny o'],['val','dostaję (zł)'],['qty','Ilość kontraktów']].map(([k,t])=>`<label>${t}</label><input type="number" step="any" min="0" data-k="${k}" value="${ng.cf[k]}">`).join('');
q('#data').prepend(c);c.oninput=e=>{ng.cf[e.target.dataset.k]=Number(e.target.value)||0;localStorage.setItem(K+'-c',JSON.stringify(ng.cf))};
let es=false,ec=false;const sb=btn('Edytuj'),cbs=[],lock=()=>q('#stx').querySelectorAll('input,select').forEach(x=>x.disabled=!es),label=()=>{sb.textContent=es?'Gotowe':'Edytuj';cbs.forEach(b=>b.textContent=ec?'Gotowe':'Edytuj świece')};
sb.onclick=()=>{es=!es;lock();label()};q('#stx>b').after(sb);
['#tlr','#gg'].forEach(s=>{const b=btn('');b.onclick=()=>{ec=!ec;label()};q(s).before(b);cbs.push(b)});
['pointerdown','pointermove','click'].forEach(n=>document.addEventListener(n,e=>{if(!ec&&e.target.closest('#tlr,#gg')&&!e.target.closest('.fut'))e.stopPropagation()},true));
q('#nav').addEventListener('click',()=>{es=ec=false;lock();label()});lock();label();
})();</script>
'''
page.write_text(h, encoding='utf-8', newline='')
