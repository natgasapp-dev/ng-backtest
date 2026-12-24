import pathlib, re, subprocess
P = pathlib.Path('index.html')
h = P.read_text(encoding='utf-8')
def cut(a, b, new):
    global h
    i = h.index(a); h = h[:i] + new + h[h.index(b, i):]
# 1. martwa stara karta pozycji
cut("const card=document.createElement('div');card.id='npc'", "const dm=q('#dm');[...dm", "")
cut("const all=()=>{form();results()};", "})();</script>", "results();setTimeout(results,1500);document.addEventListener('click',e=>{if(e.target.closest('#nav,#tlr'))setTimeout(results,80)});\n")
assert h.count('results();upd()') == 1
h = h.replace('results();upd()', 'results()')
assert h.count("q('#npc').before(c)") == 1 and h.count('content="26"') == 1
h = h.replace("q('#npc').before(c)", "q('#op').before(c)").replace('content="26"', 'content="27"')
# 2. jeden styl i jeden skrypt z poprawek
m = max(re.finditer(r'<script>(.*?)</script>', h, re.S), key=lambda m: len(m[1]))
head, tail = h[:m.end()], h[m.end():]
S = re.compile(r'<style>(.*?)</style>', re.S)
css = S.findall(tail); tail = S.sub('', tail)
X = re.compile(r'<script>(.*?)</script>', re.S)
js = X.findall(tail); tail = X.sub('', tail).replace('</body>', '').replace('</html>', '')
i = head.index('</style>')
head = head[:i] + '\n' + '\n'.join(css) + head[i:]
h = head.replace('</body></html>', '') + re.sub(r'\n\s*\n+', '\n', tail) + '<script>\n' + ''.join('try{\n' + s.strip() + '\n}catch(e){console.error(e)}\n' for s in js) + '</script>\n</body></html>\n'
P.write_text(h, encoding='utf-8', newline='')
# 3. martwy kod głównego skryptu
pathlib.Path('/tmp/c2.js').write_text(r'''
const ts=require('/tmp/ts/node_modules/typescript'),fs=require('fs');let h=fs.readFileSync('index.html','utf8');
const S=[...h.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1]).reduce((a,b)=>b.length>a.length?b:a),sf=ts.createSourceFile('a.js',S,99,true);
const DEAD=/^\$\$?\('#(op|tf|res|addo|addi|fl|so|asc|cmp|list|tpl|tsv|ig|tc|cal|pm|mt|gt|gtl|mg|sg|sgb|izt|ixn|izb|ixa|idl|sd|fa2|rn|scn|sc|cb|cf1|cf2|cfa|cfl)\b[^']*'[^)]*\)\.(on\w+)=/;
const fn=n=>ts.isArrowFunction(n)||ts.isFunctionExpression(n)||ts.isLiteralExpression(n)||ts.isObjectLiteralExpression(n)||ts.isArrayLiteralExpression(n);
const items=sf.statements.map(st=>{let names=[];if(ts.isFunctionDeclaration(st))names=[st.name.text];else if(ts.isVariableStatement(st)&&st.declarationList.declarations.every(d=>ts.isIdentifier(d.name)&&d.initializer&&fn(d.initializer)))names=st.declarationList.declarations.map(d=>d.name.text);
const refs=new Set();(function w(n){if(ts.isIdentifier(n)&&!(ts.isPropertyAccessExpression(n.parent)&&n.parent.name===n))refs.add(n.text);ts.forEachChild(n,w)})(st);return{names,refs,text:st.getFullText(),dead:DEAD.test(st.getText(sf))}});
const need=new Set(h.replace(S,'').match(/[A-Za-z_$][\w$]*/g)),live=new Set(),take=x=>{live.add(x);x.refs.forEach(r=>need.add(r))};
items.filter(x=>!x.names.length&&!x.dead).forEach(take);
for(let more=true;more;){more=false;for(const x of items)if(!live.has(x)&&!x.dead&&x.names.some(n=>need.has(n))){take(x);more=true}}
fs.writeFileSync('index.html',h.replace(S,()=>items.filter(x=>live.has(x)).map(x=>x.text).join('')+'\n'));
''', encoding='utf-8')
subprocess.run('npm i --silent --prefix /tmp/ts typescript@6.0.3', shell=True, check=True)
subprocess.run(['node', '/tmp/c2.js'], check=True)
# 4. ukryte karty HTML, do ktorych kod juz sie nie odwoluje
h = P.read_text(encoding='utf-8')
code = ''.join(re.findall(r'<script>(.*?)</script>', h, re.S))
i = 0
while True:
    m = re.compile(r'<div class="card[^"]*"[^>]*>').search(h, i)
    if not m or m.start() > h.index('</main>'): break
    d = 0
    for t in re.finditer(r'<div\b|</div>', h[m.start():]):
        d += 1 if t[0] != '</div>' else -1
        if not d: break
    end = m.start() + t.end()
    ids = re.findall(r' id="([\w-]+)"', h[m.start():end])
    if ids and not any(re.search(r"""(#|['"`])%s(?![\w-])""" % x, code) for x in ids):
        print('usuwam karte', ids[:4]); h = h[:m.start()] + h[end:]
    else: i = m.end()
P.write_text(h, encoding='utf-8', newline='')
