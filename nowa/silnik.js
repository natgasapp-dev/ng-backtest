// NG Backtest: silnik obliczeń. Bez DOM i bez zapisu danych.
(function (root) {
const HALF = 18e5, pad = n => String(n).padStart(2, '0');
const fmt = d => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}T${pad(d.getHours())}:${pad(d.getMinutes())}`;
const weekend = t => [0, 6].includes(new Date(t).getDay());
const COSTS = { spreadPct: 0, nightLong: 0, nightShort: 0, step: 0.001, value: 10, minContracts: 1, contractCost: 500, forcedPct: 0 };
const RULE = { color: null, count: 2, ema: null, emaN: 20, wr: null, wrAt: -80, band: null, bandN: 20, sub: null, bars: 6, tp: 0, sl: 0, unit: 'pkt', opposite: false };

// Brak świecy w godzinach otwarcia rynku przerywa serię.
function segments(candles, isClosed) {
  const out = [[]];
  candles.forEach((x, i) => {
    if (i) for (let m = Date.parse(candles[i - 1].t) + HALF, n = 0; m < Date.parse(x.t); m += HALF)
      if (!isClosed(fmt(new Date(m))) || ++n > 500) { out.push([]); break; }
    out[out.length - 1].push(x);
  });
  return out;
}
const last = (c, i, n) => c.slice(Math.max(0, i - n + 1), i + 1);
const sum = a => a.reduce((s, v) => s + v, 0);
function ema(c, n) { let e; return c.map(x => e = e === undefined ? x.c : e + (x.c - e) * 2 / (n + 1)); }
function williams(c, i) { const w = last(c, i, 14), hi = Math.max(...w.map(x => x.h)), lo = Math.min(...w.map(x => x.l)); return hi > lo ? (hi - c[i].c) / (hi - lo) * -100 : -50; }
function bands(c, i, n) { const v = last(c, i, n).map(x => x.c), m = sum(v) / v.length, d = Math.sqrt(sum(v.map(a => (a - m) ** 2)) / v.length); return [m - 2 * d, m + 2 * d]; }
const range = (c, i) => { const w = last(c, i, 14); return sum(w.map(x => x.h - x.l)) / w.length; };

function matches(c, i, r, avg) {
  const x = c[i];
  if (!(r.color || r.ema || r.wr || r.band || r.sub)) return false;
  if (r.color) for (let j = 0; j < r.count; j++) { const y = c[i - j]; if (!y || !(r.color === 'g' ? y.c > y.o : y.c < y.o)) return false; }
  if (r.ema && !(r.ema === 'above' ? x.c > avg[i] : x.c < avg[i])) return false;
  if (r.wr && !(r.wr === 'below' ? williams(c, i) < r.wrAt : williams(c, i) > r.wrAt)) return false;
  if (r.band) { const [lo, up] = bands(c, i, r.bandN); if (!(r.band === 'lower' ? x.l <= lo : x.h >= up)) return false; }
  return !r.sub || x.s === r.sub;
}

// Jedna pozycja naraz. Wejście na otwarciu świecy po sygnale. SL ma pierwszeństwo przed TP.
function backtest(candles, rules, costs = COSTS, isClosed = weekend) {
  const trades = [], forced = costs.forcedPct ? costs.contractCost * costs.forcedPct / 100 / costs.value * costs.step : 0;
  let open = null, signal = 0;
  for (const c of segments(candles, isClosed)) {
    const avg = { 1: ema(c, rules.long.emaN), [-1]: ema(c, rules.short.emaN) }, rule = s => s > 0 ? rules.long : rules.short;
    const hit = (i, s) => matches(c, i, rule(s), avg[s]);
    let pos = null, next = 0;
    signal = 0;
    c.forEach((x, i) => {
      if (next) {
        const r = rule(next), m = r.unit === 'pct' ? x.o / 100 : r.unit === 'range' ? range(c, i - 1) : 1;
        const sl = r.sl * m;
        pos = { side: next, entry: x.o, entryT: x.t, start: i, sl: forced ? Math.min(sl || forced, forced) : sl, tp: r.tp * m };
        next = 0;
      }
      if (pos) {
        const { side, entry, sl, tp } = pos, r = rule(side);
        let exit = null, reason = '';
        if (sl && (side > 0 ? x.l <= entry - sl : x.h >= entry + sl)) { exit = entry - side * sl; reason = 'stop loss'; }
        else if (tp && (side > 0 ? x.h >= entry + tp : x.l <= entry - tp)) { exit = entry + side * tp; reason = 'take profit'; }
        else if (r.bars && i - pos.start + 1 >= r.bars) { exit = x.c; reason = 'czas'; }
        else if (r.opposite && hit(i, -side)) { exit = x.c; reason = 'przeciwny sygnał'; }
        if (exit !== null) {
          const nights = Math.round((Date.parse(x.t.slice(0, 10)) - Date.parse(pos.entryT.slice(0, 10))) / 864e5);
          const cost = costs.spreadPct / 100 * entry + (side > 0 ? costs.nightLong : costs.nightShort) * nights;
          trades.push({ side, entry, entryT: pos.entryT, exit, exitT: x.t, reason, points: side * (exit - entry) - cost });
          pos = null;
        }
      }
      if (!pos && i >= 19) {
        const s = hit(i, 1) === hit(i, -1) ? 0 : hit(i, 1) ? 1 : -1;
        if (s) { if (i < c.length - 1) next = s; else signal = s; }
      }
    });
    open = pos;
  }
  return { trades, open, signal };
}

function stats(trades) {
  const v = trades.map(t => t.points), n = v.length, total = sum(v), wins = v.filter(a => a > 0), loss = -sum(v.filter(a => a <= 0));
  let acc = 0, top = 0, maxDD = 0;
  for (const a of v) { acc += a; top = Math.max(top, acc); maxDD = Math.max(maxDD, top - acc); }
  const mean = total / n, sd = Math.sqrt(sum(v.map(a => (a - mean) ** 2)) / (n - 1));
  return { n, total, maxDD, winRate: n ? wins.length / n : 0, avgWin: wins.length ? sum(wins) / wins.length : 0,
    avgLoss: n > wins.length ? loss / (n - wins.length) : 0, profitFactor: loss ? sum(wins) / loss : null, t: sd > 0 ? mean / (sd / Math.sqrt(n)) : 0 };
}
// Ocena tylko na nowszych 30% danych.
function evaluate(candles, trades) {
  const cut = candles.length ? candles[Math.floor(candles.length * 0.7)].t : '';
  const all = stats(trades), older = stats(trades.filter(t => t.entryT < cut)), newer = stats(trades.filter(t => t.entryT >= cut));
  const verdict = older.n < 10 || newer.n < 10 ? 'za mało danych' : older.total <= 0 || newer.total <= 0 ? 'nie potwierdza się' : newer.t < 2.6 ? 'niepewna' : 'potwierdza się';
  return { all, older, newer, verdict };
}

function autoStrategies(candles, costs = COSTS, isClosed = weekend) {
  const entries = [[{ color: 'g' }, { color: 'r' }], [{ color: 'g', ema: 'above' }, { color: 'r', ema: 'below' }], [{ ema: 'above', emaN: 50 }, { ema: 'below', emaN: 50 }],
    [{ color: 'g', count: 3 }, { color: 'r', count: 3 }], [{ wr: 'below' }, { wr: 'above', wrAt: -20 }], [{ band: 'lower' }, { band: 'upper' }]];
  const found = [];
  for (const [l, s] of entries) for (const bars of [3, 6, 12]) for (const tp of [0, 2, 4]) for (const sl of [0, 2, 4]) {
    const exit = { bars, tp, sl, unit: 'range' }, rules = { long: { ...RULE, ...l, ...exit }, short: { ...RULE, ...s, ...exit } };
    const result = backtest(candles, rules, costs, isClosed);
    found.push({ rules, result, score: evaluate(candles, result.trades) });
  }
  const ok = found.filter(f => f.score.older.n >= 20);
  const best = (name, key) => ok.length ? [{ name, ...[...ok].sort((a, b) => key(b.score.older) - key(a.score.older))[0] }] : [];
  return [...best('Najwyższa trafność', s => s.winRate), ...best('Najwięcej zarobku', s => s.total),
    ...best('Najbezpieczniejsza', s => s.total > 0 ? s.total / (s.maxDD || 1e-9) : s.total - 1e9), ...best('Najlepsza matematycznie', s => s.t)];
}

const money = (points, contracts, k = COSTS) => points / k.step * k.value * contracts;

function simulate(trades, { capital, part = 0.2, reinvest }, costs = COSTS) {
  const min = costs.minContracts * costs.contractCost;
  if (capital < min) return null;
  let equity = capital, deposits = 0, withdrawn = 0, topUps = 0, acc = 0, top = 0, maxDD = 0, ownMax = 0;
  for (const t of trades) {
    const n = Math.max(costs.minContracts, Math.floor((reinvest ? equity : capital) * part / costs.contractCost));
    const r = money(t.points, n, costs);
    equity += r; acc += r; top = Math.max(top, acc); maxDD = Math.max(maxDD, top - acc);
    if (!reinvest) {
      if (equity > capital) withdrawn += equity - capital;
      else if (equity < capital) { deposits += capital - equity; topUps++; }
      equity = capital;
    } else if (equity < min) { deposits += capital - equity; topUps++; equity = capital; }
    ownMax = Math.max(ownMax, deposits - withdrawn);
  }
  return { net: reinvest ? equity - capital - deposits : withdrawn - deposits, equity, deposits, withdrawn, topUps, maxDD, ownMax };
}

const NG = { fmt, weekend, segments, ema, williams, bands, range, matches, backtest, stats, evaluate, autoStrategies, simulate, money, COSTS, RULE };
root.NG = NG;
if (typeof module !== 'undefined') module.exports = NG;
})(typeof window !== 'undefined' ? window : globalThis);
