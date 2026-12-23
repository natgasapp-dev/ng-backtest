import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(old, new):
    global h
    assert h.count(old) == 1, f'{old}: {h.count(old)}'
    h = h.replace(old, new)
rep("b.textContent='DEMO';", "b.textContent='DEMO DATA';")
rep("else{dm.hidden=true;", "else{const b=document.createElement('button');b.id='dmb';b.className='btn s';b.textContent='REAL DATA';b.onclick=swap;q('h1').after(b);dm.hidden=true;")
rep('@media(max-width:430px){.demo h1 svg{display:none}.demo .hd{gap:4px}}', '@media(max-width:430px){h1 svg{display:none}.hd{gap:4px}#dmb{font-size:11px;padding:6px 8px;white-space:nowrap}}body:not(.demo) #dmb{color:var(--bl)}')
rep('<meta name="app-version" content="11">', '<meta name="app-version" content="12">')
h += '''<style>#md::backdrop{background:#fff;backdrop-filter:none;-webkit-backdrop-filter:none}#md{box-shadow:0 8px 40px rgba(0,0,0,.15)}
#npc{display:none}body.np #npc{display:block}body.np #today .two>div:first-child>.card:not(#npc),body.np #res,body.np #fb{display:none!important}</style>
<script>(()=>{
const op=document.querySelector('#op'),c=document.createElement('div');let want=false;
c.id='npc';c.className='card';c.innerHTML='<b>Brak otwartej pozycji</b><div class="bar"><button type="button" class="btn">Utwórz pozycję</button></div>';op.before(c);
const sync=()=>{if(db.open)want=false;document.body.classList.toggle('np',!db.open&&!want)};
c.querySelector('button').onclick=()=>{want=true;sync()};
new MutationObserver(sync).observe(op,{childList:true});sync();
document.querySelectorAll('#today summary').forEach(s=>{if(s.textContent.includes('Szczegóły świec'))s.parentNode.style.display='none'});
})();</script>
'''
page.write_text(h, encoding='utf-8', newline='')
