// Loads the REAL level generator and validator straight out of index.html, so tests can never drift from the game.
const fs = require('fs'), path = require('path');
const src = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
function slice(from, toInclusive) {
  const a = src.indexOf(from); if (a < 0) throw new Error('marker not found: ' + from);
  const b = src.indexOf(toInclusive, a); if (b < 0) throw new Error('marker not found: ' + toInclusive);
  return src.slice(a, b + toInclusive.length);
}
const gen = slice('function mulberry', 'const LEVELS = SPECS.map((sp,i) => Object.assign({ id:i }, sp, build(sp)));');
const val = slice('function validate(L){', '\n  return issues;\n}');
const factory = new Function(gen + '\n' + val + '\nreturn { LEVELS, SPECS, validate, STEP, PER_LANE };');
module.exports = Object.assign(factory(), { source: src });
