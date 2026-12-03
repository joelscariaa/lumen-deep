// Fast checks that need no browser: `npm test`
const { LEVELS, SPECS, validate, source } = require('./load_levels.js');
let fails = 0;
const ok = (c, m) => { console.log((c ? 'PASS  ' : 'FAIL  ') + m); if (!c) fails++; };

LEVELS.forEach((L, i) => {
  const issues = validate(L);
  ok(issues.length === 0, `level ${i + 1} (${L.rank}): fairness validator reports ${issues.length} issues`);
  ok(L.glowsTotal === SPECS[i].orbs, `level ${i + 1}: exactly ${SPECS[i].orbs} pearls generated (got ${L.glowsTotal})`);
  ok(SPECS[i].req <= SPECS[i].orbs, `level ${i + 1}: pass requirement ${SPECS[i].req} is attainable`);
  ok(L.ev.every(e => [0, 1, 2].includes(e.lanes[0])), `level ${i + 1}: every event is in lane 0, 1 or 2`);
});
ok(LEVELS.every((L, i) => i === 0 || L.travel < LEVELS[i - 1].travel), 'difficulty rises: arrival time shortens each level');
ok(/const VIB_WINDOW = 1\.2;/.test(source), 'vibration window constant is 1.2 s');
ok(!/<script[^>]+src=/i.test(source), 'no external scripts (single self-contained file)');
const urls = [...source.matchAll(/https?:\/\/[^\s"'<>)]+/g)].map(m => m[0]).filter(u => !/w3\.org|fonts\.(googleapis|gstatic)\.com/.test(u));
ok(urls.length === 0, 'no unexpected external URLs' + (urls.length ? ': ' + urls.join(', ') : ''));
ok(Buffer.byteLength(source) < 1024 * 1024, `file size ${(Buffer.byteLength(source) / 1024).toFixed(0)} KB is under 1 MB`);
ok(/window\.TB\s*=/.test(source), 'test hook window.TB present');
console.log(fails ? `\n${fails} check(s) failed` : '\nAll static checks passed');
process.exit(fails ? 1 : 0);
