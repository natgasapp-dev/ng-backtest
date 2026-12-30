import pathlib
page = pathlib.Path('index.html')
h = page.read_text(encoding='utf-8')
def rep(a, b, n=1):
    global h
    assert h.count(a) == n, f'{a}: {h.count(a)}'
    h = h.replace(a, b)
rep('content="44"', 'content="45"')
# wzorce w kopii danych
rep("['s','c','ps','pl','j']", "['s','c','ps','pl','j','w']", 2)
# 8: wiecej cech (dopisane na koncu, zeby zapisane wzorce sie nie zmienily)
rep("x => window.ngEIA(Date.parse(x.t))]", """x => window.ngEIA(Date.parse(x.t))],
    ['długi górny knot', (x, i) => x.h - Math.max(x.o, x.c) > Math.max(Math.abs(x.c - x.o), avg[i] * .5)],
    ['długi dolny knot', (x, i) => Math.min(x.o, x.c) - x.l > Math.max(Math.abs(x.c - x.o), avg[i] * .5)],
    ['objęcie hossy', (x, i) => i && c[i - 1].c < c[i - 1].o && x.c >= c[i - 1].o && x.o <= c[i - 1].c],
    ['objęcie bessy', (x, i) => i && c[i - 1].c > c[i - 1].o && x.c <= c[i - 1].o && x.o >= c[i - 1].c],
    ['trzy zielone z rzędu', (x, i) => i > 1 && [0, 1, 2].every(j => c[i - j].c > c[i - j].o)],
    ['trzy czerwone z rzędu', (x, i) => i > 1 && [0, 1, 2].every(j => c[i - j].c < c[i - j].o)],
    ['duża zmienność', (x, i) => x.h - x.l > avg[i] * 1.6], ['mała zmienność', (x, i) => x.h - x.l < avg[i] * .5],
    ...['poniedziałek', 'wtorek', 'środa', 'czwartek', 'piątek'].map((d, j) => [d, x => new Date(x.t).getDay() === j + 1])""")
# 7: kilka warunkow naraz, do 5 krokow, odstepy 1, 3, 10 i 30
rep("return [['zielona świeca'", "return withCombos([['zielona świeca'")
rep(".map(([name, f]) => ({ name, on: c.map((x, i) => !!f(x, i)) }));", ".map(([name, f]) => ({ name, on: c.map((x, i) => !!f(x, i)) })));")
rep("function events(c) {", """function withCombos(E) {
  const pairs = [2, 3].flatMap(a => [7, 8, 9, 10, 11, 12].map(b => [a, b])).concat([[0, 9], [1, 10], [0, 7], [1, 8]]);
  return E.concat(pairs.map(([a, b]) => ({ name: `(${E[a].name} i ${E[b].name})`, on: E[a].on.map((v, i) => v && E[b].on[i]) })));
}
function events(c) {""")
i = h.index("for (let step = 0; step < 2; step++)"); j = h.index("run({ ...p, steps: [...p.steps, e], gap })));", i) + len("run({ ...p, steps: [...p.steps, e], gap })));")
h = h[:i] + """for (let step = 0; step < 4; step++) for (const { p } of [...tested.values()].filter(r => r.p.steps.length === step + 1).sort((a, b) => b.rank - a.rank).slice(0, step ? 12 : 30))
    names.forEach((_, e) => (step ? [p.gap] : [1, 3, 10, 30]).forEach(gap => run({ ...p, steps: [...p.steps, e], gap })));""" + h[j:]
rep("verdict: r.test.t >= 2.5 + .5 * Math.log10(tried) ?", "verdict: r.test.t >= 3.5 + .5 * Math.log10(tried) ?")
page.write_text(h, encoding='utf-8', newline='')
