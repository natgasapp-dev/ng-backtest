import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
assert h.count('content="35"') == 1
h = h.replace('content="35"', 'content="36"')
h = h.replace('</style>', '\n.fold>summary,.lt summary{cursor:pointer;color:var(--bl);font-weight:600;font-size:13px}.lt>details{width:100%}.lt>details[open]>*:not(summary){margin:6px 6px 0 0}\n</style>', 1)
k = h.rindex('</script>')
h = h[:k] + r'''try{(()=>{const q=s=>document.querySelector(s),all=s=>document.querySelectorAll(s),main=q('main');
const make=(tag,cls,text)=>{const e=document.createElement(tag);e.className=cls;if(text)e.textContent=text;return e};
const fold=(title,nodes)=>{const d=make('details','fold');d.append(make('summary','',title),...nodes);return d};
function tidy(){
// 5, 7: karty zwiniete do nazwy i oceny
all('#adv .it,#auto .it').forEach(c=>{const h=c.querySelector(':scope>.hdr');if(!h||c.querySelector(':scope>.fold'))return;const keep=c.closest('#adv')?h.nextElementSibling:null;c.append(fold('Szczegóły',[...c.children].filter(e=>e!==h&&e!==keep)))});
const sd=q('#stdesc');if(sd&&sd.firstElementChild&&!sd.querySelector('.fold'))sd.append(fold('Opis: kiedy Long i kiedy Short',[...sd.children]));
// 5: jeden werdykt Twojej strategii na gorze
const m=[...all('#adv .it')].find(c=>c.querySelector('.hdr b')?.textContent==='Moja strategia');if(m){let t=q('#top1');if(!t){t=make('div','card');t.id='top1';q('#today').prepend(t)}const v=m.querySelector('.hdr').outerHTML+m.querySelector('.hdr').nextElementSibling.outerHTML;if(t.dataset.v!==v){t.dataset.v=v;t.innerHTML=v}}
// 6: ukryj pola nieuzywanych warunkow
all('#stx select[data-k]').forEach(s=>{const i=s.parentNode.querySelector(`[data-s="${s.dataset.s}"][data-k="${s.dataset.k}n"]`);if(i)i.style.display=i.previousElementSibling.style.display=s.value==='0'?'none':''});
// 8: filtry w jednym panelu
all('.lt').forEach(b=>{if(!b.querySelector(':scope>details'))b.append(fold('Filtruj i sortuj',[...b.childNodes]))})}
// 6: wyniki nad ustawieniami
const st=q('#stx'),first=st.querySelector('details');if(first){const box=make('div','');box.append(q('#srL'),q('#srS'));first.before(box)}
st.addEventListener('input',tidy);
// 9, 10, 11: porzadek w Danych
const bar=q('#dm').parentNode,card=title=>{const c=make('div','card'),b=make('div','bar');c.append(make('b','',title),b);q('#data').append(c);return b};
const app=card('Aplikacja'),btns=[...bar.children].filter(b=>!b.hidden);
const rc=q('#rc');if(rc){rc.textContent='↻ Przelicz od nowa';app.append(rc)}
const ins=q('#ins');if(ins)app.append(ins);
const demo=btns.filter(b=>/demo|Losuj/.test(b.textContent)),secret=bar.nextElementSibling;
btns.filter(b=>!demo.includes(b)).forEach(b=>app.append(b));
if(demo.length){const d=card('Demo');d.append(...demo);if(secret&&secret.tagName==='DETAILS')d.after(secret)}
const del=[...all('#hist button')].find(b=>b.textContent.trim()==='Usuń wszystkie świece');if(del)card('Usuwanie').append(del);
if(![...bar.children].some(b=>!b.hidden))bar.closest('.card').hidden=true;
const ta=q('#ta'),f=ta.closest('.f')||ta,pi=q('#pi'),d=fold('Wklej ręcznie (gdy pobieranie nie działa)',[]);f.before(d);d.append(f,pi);
new MutationObserver(tidy).observe(main,{childList:true,subtree:true});tidy()})()}catch(e){console.error(e)}
''' + h[k:]
page.write_text(h, encoding='utf-8', newline='')
