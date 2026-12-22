import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(old, new, n=1):
    global h
    assert h.count(old) == n, f'{old}: {h.count(old)}'
    h = h.replace(old, new)
rep("K='ng-backtest-v1'", "K='ng-backtest-v1'+(sessionStorage.getItem('ng-mode')==='demo'?'-demo':'')")
rep("idbGet('hc')", "idbGet('hc'+K.slice(14))")
rep("idbSet('hc',", "idbSet('hc'+K.slice(14),")
rep("localStorage.setItem(K,JSON.stringify({...db,hc:[]}))}catch(_){}", "localStorage.setItem(K,JSON.stringify({...db,hc:[]}))}catch(_){toast('Nie udało się zapisać! Wyeksportuj dane w zakładce „Dane”.')}")
rep('.gp{font:700 28px', 'text.gp{font:700 28px')
rep('.need{outline:2px solid var(--r);', '.need{outline:2px solid var(--am);')
rep('<meta name="app-version" content="8">', '<meta name="app-version" content="9">')
h += '''
<style>h1{white-space:nowrap}@media(max-width:430px){h1{font-size:17px!important}h1 svg{width:28px;height:28px}}
#md{border:0;border-radius:22px;padding:24px;width:min(340px,90vw);background:var(--card);color:var(--tx);text-align:center}#md .btn{width:100%;margin-top:10px}
@media(max-width:430px){.demo h1 svg{display:none}.demo .hd{gap:4px}}.demo #rm{display:none!important}#dmb{color:var(--am);font-weight:700}</style>
<dialog id="md"><h2>Wybierz tryb</h2><p class="mu">Prawdziwe i demo zapisują się osobno.</p><button class="btn" data-m="real">Moje prawdziwe dane</button><button class="btn s" data-m="demo">Demo (dane testowe)</button></dialog>
<script>(()=>{
const q=s=>document.querySelector(s),mode=sessionStorage.getItem('ng-mode'),md=q('#md'),gate=q('#gate'),dm=q('#dm'),bar=dm.parentNode;
const add=(t,fn)=>{const b=document.createElement('button');b.className='btn s';b.textContent=t;b.onclick=fn;bar.append(b);return b};
const swap=()=>{sessionStorage.removeItem('ng-mode');location.reload()};
md.oncancel=e=>e.preventDefault();
md.onclick=e=>{const m=e.target.dataset.m;if(!m)return;sessionStorage.setItem('ng-mode',m);if(m==='demo')location.reload();else md.close()};
if(!mode){if(gate&&gate.open)gate.addEventListener('close',()=>md.showModal());else md.showModal()}
add('Zmień tryb',swap);
if(mode==='demo'){document.body.classList.add('demo');const b=document.createElement('button');b.id='dmb';b.className='btn s';b.textContent='DEMO';b.onclick=swap;q('h1').after(b);if(!db.e.length)dm.click()}
else{dm.hidden=true;const old=e=>/^(demo|d2)/.test(e.id),n=db.e.filter(old).length,t='Usuń stare dane testowe ('+n+')';
if(n)add(t,e=>arm(e.target,t,()=>{db.e=db.e.filter(x=>!old(x));save();location.reload()}))}
})();</script>
'''
page.write_text(h, encoding='utf-8', newline='')
