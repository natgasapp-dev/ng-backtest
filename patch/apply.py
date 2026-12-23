import pathlib, subprocess
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(old, new):
    global h
    assert h.count(old) == 1, f'{old}: {h.count(old)}'
    h = h.replace(old, new)
rep("if(v!=null){T.push(v);", "if(v!=null){v-=(st.sp||0)+(st.on||0)*Math.round((Date.parse(x.t.slice(0,10))-Date.parse(A[i].t.slice(0,10)))/864e5)||0;T.push(v);")
rep("st[d.s][d.k]=Number(e.target.value)||0;", "(d.s?st[d.s]:st)[d.k]=Number(e.target.value)||0;")
inp = lambda k, t: f"""<label>{t}</label><input type="number" step="any" min="0" data-k="{k}" value="'+(st.{k}||0)+'">"""
rep("sec.innerHTML='<b>Moja strategia</b>'+", "sec.innerHTML='<b>Moja strategia</b><br>" + inp('sp', 'Spread (koszt transakcji, pkt)') + inp('on', 'Opłata za noc (pkt)') + "'+")
rep("Wynik: ${+(d*qty*pp).toFixed(3)}", "Wynik netto: ${+((d-(st.sp||0)-(st.on||0)*Math.round((new Date().setHours(0,0,0,0)-new Date(pos.t).setHours(0,0,0,0))/864e5))*qty*pp).toFixed(3)}")
rep("S:{...B,...s.S}}))", "S:{...B,...s.S},sp:+s.sp||0,on:+s.on||0}))")
rep("setTimeout(()=>{demo();go()},1200)", "setTimeout(()=>{demo();go();drawDay();drawHC()},1200)")
rep('<meta name="app-version" content="15">', '<meta name="app-version" content="16">')
page.write_text(h, encoding='utf-8', newline='')
js = r'''
const ts=require('/tmp/ts/node_modules/typescript'),fs=require('fs');
let h=fs.readFileSync('index.html','utf8');
const S=[...h.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1]).reduce((a,b)=>b.length>a.length?b:a);
const sf=ts.createSourceFile('a.js',S,99,true),STUB=['calc','drawOp','openDec','render','mount','drawIdl','drawScan','drawCal','drawTpl','demo','suggest','drawK','loadLatest'];
const items=sf.statements.map(st=>{let names=[],text=st.getFullText(),skip=null;
if(ts.isFunctionDeclaration(st)){names=[st.name.text];if(STUB.includes(names[0])){skip=st.body;text=S.slice(st.pos,st.body.getStart(sf)+1)+S.slice(st.body.end-1,st.end)}}
else if(ts.isVariableStatement(st)&&st.declarationList.declarations.every(d=>ts.isIdentifier(d.name)&&d.initializer&&(ts.isArrowFunction(d.initializer)||ts.isFunctionExpression(d.initializer)||ts.isLiteralExpression(d.initializer)||ts.isObjectLiteralExpression(d.initializer)||ts.isArrayLiteralExpression(d.initializer))))names=st.declarationList.declarations.map(d=>d.name.text);
const refs=new Set();(function w(n){if(n===skip)return;if(ts.isIdentifier(n)&&!(ts.isPropertyAccessExpression(n.parent)&&n.parent.name===n))refs.add(n.text);ts.forEachChild(n,w)})(st);
return{names,text,refs,dead:st.getText(sf).startsWith("$('#op').onclick")}});
const need=new Set(h.replace(S,'').match(/[A-Za-z_$][\w$]*/g)),live=new Set();
const take=x=>{live.add(x);x.refs.forEach(r=>need.add(r))};
items.filter(x=>!x.names.length&&!x.dead).forEach(take);
let more=true;while(more){more=false;for(const x of items)if(!live.has(x)&&!x.dead&&x.names.some(n=>need.has(n))){take(x);more=true}}
const out=items.filter(x=>live.has(x)).map(x=>x.text).join('');
console.log('JS',S.length,'->',out.length);
fs.writeFileSync('index.html',h.replace(S,()=>'\n'+out+'\n'));
'''
pathlib.Path('/tmp/clean.js').write_text(js, encoding='utf-8')
subprocess.run('npm i --silent --prefix /tmp/ts typescript@6.0.3', shell=True, check=True)
subprocess.run(['node', '/tmp/clean.js'], check=True)
