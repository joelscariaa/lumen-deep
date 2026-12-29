// Fast checks that need no browser: `npm test`
const { LEVELS, SPECS, validate, source } = require('./load_levels.js');
let fails = 0;
const ok = (c, m) => { console.log((c ? 'PASS  ' : 'FAIL  ') + m); if (!c) fails++; };

LEVELS.forEach((L, i) => {
  const issues = validate(L);
  ok(issues.length === 0, `level ${i + 1} (${L.rank}): fairness validator reports ${issues.length} issues`);
  ok(L.glowsTotal === SPECS[i].orbs, `level ${i + 1}: exactly ${SPECS[i].orbs} rewards generated (got ${L.glowsTotal})`);
  ok(SPECS[i].req <= SPECS[i].orbs, `level ${i + 1}: pass requirement ${SPECS[i].req} is attainable`);
  ok(L.ev.every(e => [0, 1, 2].includes(e.lanes[0])), `level ${i + 1}: every event is in lane 0, 1 or 2`);
});
ok(LEVELS.every((L, i) => i % 3 === 0 || L.travel < LEVELS[i - 1].travel), 'difficulty rises: arrival time shortens each level, in each world');
ok(LEVELS.length === 6 && (source.match(/^  '(Dive|Drive) (one|two|three)\. /gm) || []).length === 6, 'two worlds of three levels, each with its own spoken brief');
ok(LEVELS.slice(3).every((L, i) => JSON.stringify(L.ev) !== JSON.stringify(LEVELS[i].ev)), 'the snow road levels are new runs, not copies of the dives');
ok(/const VIB_WINDOW = 1\.2;/.test(source), 'vibration window constant is 1.2 s');
ok(!/<script[^>]+src=/i.test(source), 'no external scripts (single self-contained file)');
const urls = [...source.matchAll(/https?:\/\/[^\s"'<>)]+/g)].map(m => m[0]).filter(u => !/w3\.org|fonts\.(googleapis|gstatic)\.com/.test(u));
ok(urls.length === 0, 'no unexpected external URLs' + (urls.length ? ': ' + urls.join(', ') : ''));
ok(Buffer.byteLength(source) < 1024 * 1024, `file size ${(Buffer.byteLength(source) / 1024).toFixed(0)} KB is under 1 MB`);
ok(/window\.TB\s*=/.test(source), 'test hook window.TB present');
// actions: bonus moves must never need or reveal anything the player cannot hear or feel
const cut = (a, b) => source.slice(source.indexOf(a), source.indexOf(b, source.indexOf(a)));
const A = new Function(cut('const CLOSE_T', 'const canBurst') + 'return { CLOSE_T, BURST_T, isNear, inBurst };')();
ok(A.CLOSE_T < 1.2, 'close call window sits inside the vibration window');
ok(A.isNear(1, 1, 2, .5) && !A.isNear(1, 1, 2, A.CLOSE_T + .1) && !A.isNear(0, 1, 2, .5) && !A.isNear(1, 1, 2, 0), 'close call: only for leaving the jellyfish lane, late, before it arrives');
ok(A.inBurst(1) && !A.inBurst(A.BURST_T + .1) && !A.inBurst(-1), 'lure burst: only jellyfish about to arrive');
ok(/pan < -\.01 \? \.9 : pan > \.01 \? \.1 : \.7/.test(source) && /pan < -\.01 \? \.1 : pan > \.01 \? \.9 : \.7/.test(source), 'cue ear split is 90 / 10, equal in the centre');
ok(!/echo/.test(cut('function ping(', '\n}')), 'the cue never goes through the echo');
console.log(fails ? `\n${fails} check(s) failed` : '\nAll static checks passed');
process.exit(fails ? 1 : 0);
