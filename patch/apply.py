import pathlib

def rep(text, old, new):
    assert text.count(old) == 1, 'Nie znaleziono dokładnie raz: ' + old
    return text.replace(old, new)

icons = {
    'ic-now': 'M8.6 1C9 4 13 6 13 10a5 5 0 0 1-10 0c0-2 1-3.3 2-4.3 0 1.3.6 2.1 1.4 2.4C6 5.5 7 2.8 8.6 1z',
    'ic-hist': 'M3 6h1V4h1v2h1v6H5v2H4v-2H3zM7.5 4h1V2h1v2h1v7h-1v2h-1v-2h-1zM12 2h1V1h1v1h1v7h-1v2h-1V9h-1z',
    'ic-strat': 'M1 3h7V1.5h3V3h4v2h-4v1.5H8V5H1zM1 11h3V9.5h3V11h8v2H7v1.5H4V13H1z',
    'ic-data': 'M8 1c3.3 0 6 1 6 2.3S11.3 5.6 8 5.6 2 4.6 2 3.3 4.7 1 8 1zM2 5.5c1.2 1 3.4 1.6 6 1.6s4.8-.6 6-1.6v3c0 1.3-2.7 2.3-6 2.3s-6-1-6-2.3zM2 10.7c1.2 1 3.4 1.6 6 1.6s4.8-.6 6-1.6v2c0 1.3-2.7 2.3-6 2.3s-6-1-6-2.3z',
}
page = pathlib.Path('index.html')
html = page.read_text(encoding='utf-8')
symbols = ''.join(f'<symbol id="{n}" viewBox="0 0 16 16"><path d="{d}"/></symbol>\n' for n, d in icons.items())
html = rep(html, '<symbol id="ic-note"', symbols + '<symbol id="ic-note"')
for tab, old, new in (('today" class="on', 'ic-wr', 'ic-now'), ('hist', 'ic-band', 'ic-hist'),
                      ('str', 'ic-star', 'ic-strat'), ('data', 'ic-note', 'ic-data')):
    start = f'<button data-t="{tab}"><svg class="i"><use href="#'
    html = rep(html, start + old + '"', start + new + '"')
html = rep(html, '<meta name="app-version" content="7">', '<meta name="app-version" content="8">')
page.write_text(html, encoding='utf-8', newline='')
