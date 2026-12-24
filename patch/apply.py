import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(old, new):
    global h
    assert h.count(old) == 1, f'{old}: {h.count(old)}'
    h = h.replace(old, new)
rep("${inp('pc','Cena teraz',cur)}", """<p>Cena teraz (z ostatniej świecy): <b>${cur===''?'brak':cur}</b><br><small class="mu">Zmienisz ją w świecy pod „···”.</small></p><input type="hidden" id="pc" value="${cur}">""")
rep("return toast('Wpisz cenę.')", "return toast('Najpierw wpisz cenę w świecy (···).')")
rep("card.oninput=e=>{", "document.addEventListener('close',e=>{if(e.target.querySelector('#cdt'))setTimeout(form,50)},true);card.oninput=e=>{")
rep("v-=cf.sp+(k==='L'?cf.nl:cf.ns)", "v-=cf.sp*p/100+(k==='L'?cf.nl:cf.ns)")
rep("money(d-cf.sp-", "money(d-cf.sp*pos.p/100-")
rep("z(move-ng.cf.sp)", "z(move-ng.cf.sp*t.p/100)")
rep("ng.cf[e.target.dataset.k]=Number(e.target.value)||0;", "ng.cf[e.target.dataset.k]=parseFloat(String(e.target.value).replace(',','.'))||0;if(e.target.dataset.k==='sp')ng.cf.pct=1;")
rep('<meta name="app-version" content="22">', '<meta name="app-version" content="23">')
h += '''<style>.hd #bell{flex:none;min-width:30px;padding:4px 6px}.hd #bell>svg{width:18px;height:18px;flex:none;display:block;color:var(--bl)}#rc{font-size:18px}#auto :disabled{opacity:.7}</style>
<script>(()=>{
const q=s=>document.querySelector(s),btn=(t)=>{const b=document.createElement('button');b.type='button';b.className='btn s';b.textContent=t;return b};
const rc=btn('↻');rc.id='rc';rc.ariaLabel='Przelicz jeszcze raz';rc.onclick=()=>{sessionStorage.setItem('ng-tab',q('#nav .on').dataset.t);location.reload()};(q('#dmb')||q('h1')).after(rc);
const tab=sessionStorage.getItem('ng-tab');if(tab){sessionStorage.removeItem('ng-tab');setTimeout(()=>{q(`#nav [data-t=${tab}]`).click();toast('Przeliczone od nowa.')},1900)}
const au=q('#auto');let ed=false;const lock=()=>{let b=au.querySelector('.ea');if(!au.firstChild)return;if(!b){b=btn('');b.classList.add('ea');b.onclick=()=>{ed=!ed;lock()};au.querySelector('b').after(b)}const t=ed?'Gotowe':'Edytuj';if(b.textContent!==t)b.textContent=t;au.querySelectorAll('input,select').forEach(x=>x.disabled=!ed)};
new MutationObserver(lock).observe(au,{childList:true});q('#nav').addEventListener('click',()=>{ed=false;lock()});
const i=q('#cfg [data-k=sp]'),show=()=>i.value=String(ng.cf.sp).replace('.',',')+' %';i.type='text';i.inputMode='decimal';i.previousElementSibling.textContent='Spread (% ceny)';i.onfocus=()=>i.value=ng.cf.sp||'';i.onblur=show;show();
setTimeout(()=>{if(ng.cf.pct)return;const L=db.hc.filter(c=>c.o!=null).pop();if(ng.cf.sp){if(!L)return;ng.cf.sp=+(ng.cf.sp/L.c*100).toFixed(3)}ng.cf.pct=1;localStorage.setItem(K+'-c',JSON.stringify(ng.cf));show()},1800);
})();</script>
'''
page.write_text(h, encoding='utf-8', newline='')
