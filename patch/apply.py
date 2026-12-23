import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(old, new):
    global h
    assert h.count(old) == 1, f'{old}: {h.count(old)}'
    h = h.replace(old, new)
rep('.closest(&quot;.card&quot;).scrollIntoView()', '.closest(&quot;.card&quot;);document.querySelector(&quot;.hbc&quot;).click()')
rep('<meta name="app-version" content="10">', '<meta name="app-version" content="11">')
h += '''<style>#hist.candles>*:not(#hsub):not(.hcc),#hist:not(.candles)>.hcc{display:none!important}
#tf .grp>.sec{cursor:pointer}#tf .grp>.sec::after{content:' ▾'}#tf .grp.shut>.sec::after{content:' ▸'}#tf .grp.shut>*:not(.sec){display:none!important}
#res:not(.all)>.rec~*:not(.xm){display:none!important}</style>
<script>(()=>{
const q=s=>document.querySelector(s),all=s=>document.querySelectorAll(s),btn=(t,c)=>{const b=document.createElement('button');b.type='button';b.className=c;b.textContent=t;return b};
const hist=q('#hist'),list=q('#list'),res=q('#res');
q('#gg').closest('.card').classList.add('hcc');
all('[data-sub=hist]').forEach(hb=>{const c=btn('Świece','hbc');hb.after(c);c.onclick=()=>{hb.click();hist.classList.add('candles');hb.classList.remove('on');c.classList.add('on')}});
document.addEventListener('click',e=>{if(e.target.closest('[data-sub]')){hist.classList.remove('candles');all('.hbc').forEach(b=>b.classList.remove('on'))}
const s=e.target.closest('#tf .grp>.sec');if(s)s.parentNode.classList.toggle('shut')},true);
let n=20;const st=document.head.appendChild(document.createElement('style')),more=btn('Pokaż więcej','btn s');list.after(more);
const page=()=>{st.textContent='#list>article:nth-of-type(n+'+(n+1)+'){display:none}';more.hidden=list.querySelectorAll(':scope>article').length<=n};
more.onclick=()=>{n+=20;page()};new MutationObserver(page).observe(list,{childList:true});page();
const xm=()=>{const r=res.querySelector(':scope>.rec');if(!r||res.querySelector(':scope>.xm'))return;const b=btn(res.classList.contains('all')?'Ukryj szczegóły':'Szczegóły','btn s xm');b.onclick=()=>{b.textContent=res.classList.toggle('all')?'Ukryj szczegóły':'Szczegóły'};r.after(b)};
new MutationObserver(xm).observe(res,{childList:true});xm();
const hadd=q('#hadd'),f=document.createElement('input');f.type='file';f.accept='.csv,text/csv';f.hidden=true;
const imp=btn('Wczytaj plik CSV','btn s');imp.onclick=()=>f.click();hadd.after(imp,f);
f.onchange=async()=>{const t=await f.files[0].text();q('#hx').value=t.split(/\\r?\\n/).filter(l=>/^\\d/.test(l)).map(l=>l.split(',').slice(0,5).join(',')).join('\\n');q('#hx').dispatchEvent(new Event('input',{bubbles:true}));f.value='';toast('Plik wczytany. Sprawdź i kliknij „Dodaj świece”.')};
})();</script>
'''
page.write_text(h, encoding='utf-8', newline='')
