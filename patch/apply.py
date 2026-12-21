import re, subprocess, pathlib
P = pathlib.Path

def rep(text, old, new):
    assert text.count(old) == 1, 'Nie znaleziono dokładnie raz: ' + old
    return text.replace(old, new)

svg = P('icon.svg').read_text(encoding='utf-8')
tight = rep(svg, 'viewBox="0 0 1932 1932"', 'viewBox="240 229 1440 1440"')
P('/tmp/tight.svg').write_text(tight, encoding='utf-8')

for name, size, src in (('icon-512.png', 512, 'icon.svg'), ('icon-192.png', 192, 'icon.svg'),
                        ('apple-touch-icon.png', 180, 'icon.svg'), ('favicon.png', 64, '/tmp/tight.svg')):
    subprocess.run(['rsvg-convert', '-w', str(size), '-h', str(size), src, '-o', name], check=True)

page = P('index.html')
html = page.read_text(encoding='utf-8')
logo = tight.replace('<svg ', '<svg width="34" height="34" aria-hidden="true" style="flex:none;border-radius:10px;box-shadow:0 0 0 1px var(--ln)" ', 1)
logo = ''.join(line.strip() for line in logo.splitlines())
html = rep(html, '<h1><span class="ib lg"><svg class="i"><use href="#ic-ema"/></svg></span>NG Backtest</h1>',
           '<h1>' + logo + 'NG Backtest</h1>')
html = rep(html, '<meta name="app-version" content="6">', '<meta name="app-version" content="7">')
page.write_text(html, encoding='utf-8', newline='')

man = P('manifest.webmanifest')
man.write_text(rep(man.read_text(encoding='utf-8'), '"background_color": "#1c1c1e"', '"background_color": "#ffffff"'), encoding='utf-8', newline='')
