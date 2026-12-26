// NG Backtest: szukanie wzorców sekwencyjnych. Wymaga silnik.js.
(function (root) {
const NG = root.NG || require('./silnik.js');
function events(c) {
  const e = NG.ema(c, 20), wr = c.map((_, i) => NG.williams(c, i)), avg = c.map((_, i) => NG.range(c, i)), band = c.map((_, i) => NG.bands(c, i, 20));
  const before = i => c.slice(Math.max(0, i - 10), i), hour = x => +x.t.slice(11, 13);
  return [['zielona świeca', x => x.c > x.o], ['czerwona świeca', x => x.c < x.o],
    ['duża zielona', (x, i) => x.c - x.o > avg[i]], ['duża czerwona', (x, i) => x.o - x.c > avg[i]], ['mała świeca', (x, i) => Math.abs(x.c - x.o) < avg[i] * .2],
    ['przebicie EMA w górę', (x, i) => i && c[i - 1].c <= e[i - 1] && x.c > e[i]], ['przebicie EMA w dół', (x, i) => i && c[i - 1].c >= e[i - 1] && x.c < e[i]],
    ['%R od −100 do −80', (x, i) => wr[i] <= -80], ['%R od −20 do 0', (x, i) => wr[i] >= -20],
    ['dotknięcie dolnej wstęgi', (x, i) => x.l <= band[i][0]], ['dotknięcie górnej wstęgi', (x, i) => x.h >= band[i][1]],
    ['nowy dołek z 10 świec', (x, i) => i > 9 && x.l < Math.min(...before(i).map(y => y.l))], ['nowy szczyt z 10 świec', (x, i) => i > 9 && x.h > Math.max(...before(i).map(y => y.h))],
    ['podświeczka zielona', x => x.s === 'g'], ['podświeczka czerwona', x => x.s === 'r'],
    ['godzina 0–8', x => hour(x) < 8], ['godzina 8–16', x => hour(x) >= 8 && hour(x) < 16], ['godzina 16–24', x => hour(x) >= 16]
  ].map(([name, f]) => ({ name, on: c.map((x, i) => !!f(x, i)) }));
}
// Kroki po kolei, każdy najwyżej `gap` świec po poprzednim; `not` nie może wystąpić po drodze.
function signals(E, p, n) {
  const seen = p.steps.map(() => -1e9), out = [], last = p.steps.length - 1;
  let block = -1e9;
  for (let i = 0; i < n; i++) {
    for (let k = last; k > 0; k--) if (E[p.steps[k]].on[i] && seen[k - 1] < i && i - seen[k - 1] <= p.gap && block <= seen[k - 1]) seen[k] = i;
    if (E[p.steps[0]].on[i]) seen[0] = i;
    if (seen[last] === i) out.push(i);
    if (p.not !== null && E[p.not].on[i]) block = i;
  }
  return out;
}
function score(v) {
  const n = v.length, total = v.reduce((s, x) => s + x, 0), mean = total / n, sd = Math.sqrt(v.reduce((s, x) => s + (x - mean) ** 2, 0) / (n - 1));
  return { n, total, winRate: v.filter(x => x > 0).length / n, t: n > 1 && sd > 0 ? mean / (sd / Math.sqrt(n)) : 0 };
}
// Szuka na starszych 60% danych, sprawdza na nowszych 40%.
function search(candles, { spreadPct = 0 } = {}) {
  const parts = NG.segments(candles, NG.weekend).map(c => ({ c, E: events(c) })), cut = candles[Math.floor(candles.length * .6)].t;
  const names = parts[0].E.map(e => e.name), tested = new Map();
  const run = p => {
    const key = JSON.stringify(p);
    if (tested.has(key)) return;
    const train = [], test = [];
    for (const { c, E } of parts) {
      let free = 0;
      for (const i of signals(E, p, c.length)) {
        const a = i + 1, b = a + p.bars - 1;
        if (i < free || b >= c.length) continue;
        (c[a].t < cut ? train : test).push(p.side * (c[b].c - c[a].o) - spreadPct / 100 * c[a].o);
        free = b;
      }
    }
    const s = score(train);
    tested.set(key, { p, train: s, test: score(test), rank: s.n >= 20 ? s.t : -1e9 });
  };
  const top = () => [...tested.values()].sort((a, b) => b.rank - a.rank).slice(0, 30);
  names.forEach((_, e) => [1, -1].forEach(side => [3, 6, 12].forEach(bars => run({ steps: [e], gap: 0, not: null, side, bars }))));
  for (let step = 0; step < 2; step++) for (const { p } of top()) if (p.steps.length < 3) names.forEach((_, e) => [3, 10].forEach(gap => run({ ...p, steps: [...p.steps, e], gap })));
  for (const { p } of top()) if (p.steps.length > 1) names.forEach((_, not) => run({ ...p, not }));
  const found = [], used = new Set();
  for (const r of [...tested.values()].sort((a, b) => b.rank - a.rank)) {
    const key = r.p.steps.join() + r.p.side;
    if (r.rank < 2 || used.has(key) || r.test.n < 8 || r.test.total <= 0) continue;
    used.add(key);
    found.push({ ...r, verdict: r.test.t >= 2.5 ? 'potwierdza się' : 'niepewna', text: r.p.steps.map(i => names[i]).join(` → (do ${r.p.gap} świec) `) + (r.p.not === null ? '' : `, bez: ${names[r.p.not]}`) });
    if (found.length === 5) break;
  }
  return { tested: tested.size, found };
}
// Losowe świece; opcjonalnie z ukrytym wzorcem, który powtarza się co 50–90 świec.
function sample(seed, hidden) {
  let r = seed % 2147483646 + 1, p = 3, at = 40, i = 0;
  const rnd = () => (r = r * 48271 % 2147483647) / 2147483647, out = [], side = rnd() < .5 ? 1 : -1;
  for (let m = new Date(2026, 6, 1).getTime(); out.length < 3000; m += 18e5) {
    const t = NG.fmt(new Date(m));
    if (NG.weekend(t)) continue;
    let d = (rnd() - .5) * .02;
    if (hidden) {
      const k = i - at;
      if (k === 0) d = -.045 * side;
      if (k === 2) d = .04 * side;
      if (k > 2 && k < 10) d += .012 * side;
      if (k === 10) at = i + 40 + Math.floor(rnd() * 40);
    }
    const o = p, c = o + d;
    out.push({ t, o, c, h: Math.max(o, c) + rnd() * .004, l: Math.min(o, c) - rnd() * .004, s: rnd() < .5 ? 'g' : 'r' });
    p = c; i++;
  }
  const text = side > 0 ? 'duża czerwona → duża zielona → wzrost (Long)' : 'duża zielona → duża czerwona → spadek (Short)';
  return { candles: out, secret: hidden ? text : 'brak, czysty przypadek' };
}
const api = { events, signals, search, sample };
root.Wzorce = api;
if (typeof module !== 'undefined') module.exports = api;
})(typeof window !== 'undefined' ? window : globalThis);
