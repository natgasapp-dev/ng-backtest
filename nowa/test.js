// Uruchom: node nowa/test.js
const assert = require('assert'), NG = require('./silnik.js');
const bar = (i, o, c, h = Math.max(o, c), l = Math.min(o, c)) => ({ t: NG.fmt(new Date(2026, 11, 1, 0, i * 30)), o, h, l, c });
const flat = Array.from({ length: 19 }, (_, i) => bar(i, 3, 3));
const rules = { long: { ...NG.RULE, color: 'g', count: 1, bars: 2 }, short: { ...NG.RULE } };
const A = [...flat, bar(19, 3, 3.1), bar(20, 3.2, 3.3), bar(21, 3.3, 3.4)];
let t = NG.backtest(A, rules).trades;
assert.strictEqual(t[0].entry, 3.2);                       // otwarcie następnej świecy
assert.ok(Math.abs(t[0].points - 0.2) < 1e-9);
t = NG.backtest([...flat, bar(19, 3, 3.1), bar(20, 3.2, 3.2, 3.5, 2.9)], { ...rules, long: { ...rules.long, sl: 0.1, tp: 0.1 } }).trades;
assert.strictEqual(t[0].reason, 'stop loss');              // SL przed TP
assert.strictEqual(NG.backtest([...flat, bar(19, 3, 3.1), bar(25, 3.2, 3.3)], rules).trades.length, 0); // luka
const sim = NG.simulate([{ points: -0.01 }, { points: 0.01 }], { capital: 1000, part: 0.5, reinvest: false });
assert.deepStrictEqual([sim.deposits, sim.withdrawn, sim.ownMax], [100, 100, 100]);
console.log('OK: wszystkie testy przeszły');
