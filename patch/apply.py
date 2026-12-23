import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(old, new):
    global h
    assert h.count(old) == 1, f'{old}: {h.count(old)}'
    h = h.replace(old, new)
rep("tpl:db.tpl,hc:db.hc},null,1)", "tpl:db.tpl,hc:db.hc,x:Object.fromEntries(['s','c','p'].map(k=>[k,localStorage.getItem(K+'-'+k)]))},null,1)")
rep("save();render();drawTpl();drawHC();calc()}catch(_)", "save();render();drawTpl();drawHC();calc();if(j.x){for(const k of ['s','c','p'])if(typeof j.x[k]==='string'&&(k!=='p'||(localStorage.getItem(K+'-p')||'null')==='null'))localStorage.setItem(K+'-'+k,j.x[k]);setTimeout(()=>location.reload(),1500)}}catch(_)")
rep("d.append(a,b,", "const m=document.createElement('button');m.type='button';m.className='dots';m.textContent='···';m.ariaLabel='Dane świecy '+t.slice(11);m.style.visibility=f?'hidden':'';m.onclick=()=>openCd(t);d.append(m,a,b,")
rep("const go=()=>{draw();row.scrollLeft=row.scrollWidth};", "const go=()=>{draw();row.scrollLeft=row.scrollWidth};document.addEventListener('close',e=>{if(e.target.querySelector('#cdt'))go()},true);")
rep("$('#cdt').textContent='Świeca '+t.replace('T',' ');", "$('#cdt').textContent='Świeca '+t.slice(0,10).split('-').reverse().join('.')+' '+t.slice(11);")
rep('<meta name="app-version" content="17">', '<meta name="app-version" content="18">')
h += '''<style>#tlr button.dots{height:24px;border:0;color:var(--mu)}#tlr button.dots+button{height:46px;margin:0}</style>
<script>TS.splice(0,TS.length,
['Aktualna','Utwórz pozycję, aby zobaczyć sygnał i świece. Otwierasz Long lub Short, a aplikacja liczy wynik po kosztach.'],
['Świece','Dotknij „Edytuj świece”. Dotknięcie zmienia kolor, mała kratka to podświeczka, a „···” otwiera dane i ceny świecy. „Następna” pozwala sprawdzić „co jeśli”.'],
['Historia','Świece wpiszesz ręcznie lub z CSV. Kalendarz sam liczy transakcje i porównuje strategie. Strategie używają tylko świec z cenami.'],
['Strategia','Dotknij „Edytuj” i ustaw osobno Long i Short: kiedy wejść i kiedy zakończyć.'],
['Dane','Wpisz spread, opłaty za noc i przelicznik na złote. „Eksportuj dane” zapisuje pełną kopię: świece, strategię, koszty i otwartą pozycję.']);
if(document.querySelector('#tut').closest('dialog')?.open){TI=0;tut()}</script>
'''
page.write_text(h, encoding='utf-8', newline='')
