// Blind-player simulation of Lumen Deep: baseline vibration rule vs the current 1.2 s rule.
// The agent gets ONLY what a blind player gets: the orb ping (stereo pan + loudness), vibration on/off + strength,
// the whoosh, edge bump, absorb ting, miss tone and hit thump. It never sees lanes or objects.
// Human limits: reaction time, motor time per tap, imperfect pan judgement, lane-tracking drift.
const { LEVELS } = require('./load_levels.js');

function rng(seed){ let a = seed >>> 0; return () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a>>>15, 1|a); t = t + Math.imul(t ^ t>>>7, 61|t) ^ t; return ((t ^ t>>>14) >>> 0)/4294967296; }; }
const gauss = r => { let u = 0; for (let i=0;i<6;i++) u += r(); return (u-3)/Math.sqrt(.5); };

const PROFILES = {
  novice:  { rt:.48, rtSd:.10, motor:.24, panErr:.35, dodgeAt:.0,  laneLost:.06, name:'first-time blind player' },
  average: { rt:.36, rtSd:.08, motor:.18, panErr:.22, dodgeAt:.25, laneLost:.03, name:'experienced blind gamer' },
  expert:  { rt:.27, rtSd:.05, motor:.13, panErr:.10, dodgeAt:.45, laneLost:.01, name:'expert audio-game player' }
};

function play(L, prof, seed, CURRENT){
  const r = rng(seed), dt = .01;
  const objs = L.ev.map(e => ({ type:e.type, lane:e.lanes[0], t:e.t, arrive:e.t + L.travel, done:false, nextPing:0, firstHeard:null, pings:0 }));
  let lane = 1, believed = 1, now = 0, queue = [], busyUntil = 0, vibOn = false, vibStart = null, lastPing = null;
  const out = { orbs:0, hits:0, missed:[], hitLog:[], pings:0, silentGaps:[], conflicts:0, wrongDodges:0, edgeBumps:0, laneLostEvents:0 };
  let lastCueAt = 0;
  const react = () => Math.max(.15, prof.rt + gauss(r)*prof.rtSd);
  function schedule(dir, at){ queue.push({ dir, at }); }
  function plan(targetOffset, why){
    queue = []; let t = now + react();
    const n = Math.abs(targetOffset);
    for (let i=0;i<n;i++){ schedule(Math.sign(targetOffset), t); t += prof.motor; }
    busyUntil = t;
  }
  const spawned = o => o.t <= now;
  while (now < L.end){
    // ---- execute queued taps
    while (queue.length && queue[0].at <= now){
      const { dir } = queue.shift(); const n = lane + dir;
      if (n < 0 || n > 2){ out.edgeBumps++; believed = lane; lastCueAt = now; continue; }   // bump tells you you're at the edge
      lane = n; believed += dir; lastCueAt = now;
      if (r() < prof.laneLost*(CURRENT?.3:1)){ believed += (r()<.5?-1:1); out.laneLostEvents++; }       // lost count of lanes (double tap / missed whoosh)
      const g = objs.filter(o => o.type==='glow' && !o.done && spawned(o)).sort((a,b)=>a.arrive-b.arrive)[0];
      if (g) g.nextPing = now + .34;
    }
    // ---- nearest orb ping (the only orb ever heard)
    const g = objs.filter(o => o.type==='glow' && !o.done && spawned(o)).sort((a,b)=>a.arrive-b.arrive)[0];
    if (g && now >= g.nextPing){
      const c = Math.max(0, Math.min(1, 1-(g.arrive-now)/L.travel));
      g.nextPing = now + (1 - .72*c); g.pings++; out.pings++; lastCueAt = now;
      if (g.firstHeard === null) g.firstHeard = now;
      let off = g.lane - lane;                                  // true relative offset
      // perception: centre is easy; one lane (pan .7) vs two lanes (pan 1) is easy to confuse
      let p = off;
      if (off !== 0 && r() < prof.panErr*(CURRENT?.35:1)) p = Math.abs(off) === 1 ? 2*Math.sign(off) : Math.sign(off);
      if (off === 0 && r() < prof.panErr*.15) p = r()<.5?-1:1;
      lastPing = { at:now, off:p, orb:g };
      if (!(vibOn) && p !== 0 && now >= busyUntil - .05) plan(p, 'ping');
      if (vibOn && p !== 0 && now >= busyUntil - .05) plan(p, 'ping-during-vib');
    }
    // ---- vibration: rock in MY lane, c>0
    let rockC = -1;
    for (const o of objs) if (o.type==='rock' && !o.done && spawned(o) && o.lane === lane){
      if (!CURRENT){ const c = 1-(o.arrive-now)/L.travel; if (c > 0) rockC = Math.max(rockC, c); }
      else { const tl = o.arrive-now; if (tl <= 1.2 && !objs.some(x => x.type==='glow' && !x.done && spawned(x) && x.lane===lane && x.arrive < o.arrive)) rockC = Math.max(rockC, Math.max(0, 1-tl/1.2)); }
    }
    if (rockC >= 0){
      lastCueAt = now;
      if (!vibOn){ vibOn = true; vibStart = now; }
      if (rockC >= prof.dodgeAt && now >= busyUntil){
        // which way? use last orb direction if it said "go somewhere", else guess (inward if believed at an edge)
        let dir;
        if (lastPing && lastPing.off !== 0 && now - lastPing.at < 1.2) dir = Math.sign(lastPing.off);
        else if (believed <= 0) dir = 1; else if (believed >= 2) dir = -1; else dir = r()<.5?-1:1;
        // conflict: orb is centred (in my lane) but I am vibrating -> I leave my orb
        if (lastPing && lastPing.off === 0 && now - lastPing.at < 1.2){ out.conflicts++; lastPing.orb.leftForVib = true; }
        plan(dir, 'dodge');
      }
    } else vibOn = false;
    // ---- silence gaps (no cue at all)
    if (now - lastCueAt > 1.5 && !out.silentGaps.some(s => Math.abs(s - lastCueAt) < .01)) out.silentGaps.push(lastCueAt);
    // ---- resolve arrivals
    for (const o of objs){
      if (o.done || now < o.arrive) continue; o.done = true;
      if (o.type === 'glow'){
        if (o.lane === lane) out.orbs++;
        else {
          const heardFor = o.firstHeard === null ? 0 : o.arrive - o.firstHeard;
          const need = prof.rt + prof.motor*Math.abs(o.lane - lane);
          const vibSame = objs.some(x => x.type==='rock' && Math.abs(x.arrive - o.arrive) < .05 && x.lane === lane);
          let cause = o.firstHeard === null ? 'never heard (another orb was nearer)' : heardFor < need + .15 ? 'heard too late to reach' : 'misjudged direction / distance';
          if (o.leftForVib) cause = 'left the orb lane because of vibration';
          out.missed.push({ at:o.arrive.toFixed(1), cause, pings:o.pings, heardFor:+heardFor.toFixed(2) });
        }
      } else if (o.lane === lane){
        out.hits++;
        const withOrb = objs.find(x => x.type==='glow' && Math.abs(x.arrive - o.arrive) < .05);
        out.hitLog.push({ at:o.arrive.toFixed(1), cause: withOrb ? 'dodged the wrong way / too slow (orb was the escape)' : 'no orb at this beat: no hint which way is safe' });
      }
    }
    now += dt;
  }
  out.pass = out.orbs >= L.req;
  return out;
}


function batch(CURRENT){
  const runs = [], names = Object.keys(PROFILES);
  for (let i=0;i<198;i++){ const li=i%6, pn=names[Math.floor(i/6)%3], L=LEVELS[li]; runs.push({ i, level:li+1, profile:pn, ...play(L, PROFILES[pn], 1000+i, CURRENT), total:L.glowsTotal, req:L.req }); }
  return runs;
}
const A = batch(false), B = batch(true);
function summ(runs){
  const agg = {};
  for (const R of runs){ const k = `L${R.level} ${R.profile}`; agg[k] = agg[k] || { n:0, pass:0, orbs:0, total:0, hits:0, conf:0, lost:0 }; const a = agg[k]; a.n++; a.pass += R.pass; a.orbs += R.orbs; a.total += R.total; a.hits += R.hits; a.conf += R.conflicts; a.lost += R.laneLostEvents; }
  return agg;
}
const sa = summ(A), sb = summ(B);
console.log('config'.padEnd(18),'| baseline pass  orbs%  hits  veto-conflicts | current pass  orbs%  hits  veto-conflicts');
Object.keys(sa).sort().forEach(k => { const a=sa[k], b=sb[k]; const f=x=>`${String(x.pass).padStart(2)}/${x.n}   ${(100*x.orbs/x.total).toFixed(0).padStart(3)}%  ${(x.hits/x.n).toFixed(1).padStart(4)}  ${(x.conf/x.n).toFixed(1).padStart(5)}`; console.log(k.padEnd(18),'|',f(a),'      |',f(b)); });
const cnt = (runs,key) => { const c={}; runs.forEach(R => R[key].forEach(m => { const k=m.cause; c[k]=(c[k]||0)+1; })); return c; };
console.log('\nMISSED ORBS  baseline', cnt(A,'missed'), '\n             current', cnt(B,'missed'));
console.log('HITS         baseline', cnt(A,'hitLog'), '\n             current', cnt(B,'hitLog'));
console.log('\nPASSED  baseline', A.filter(r=>r.pass).length,`/${A.length}   current`, B.filter(r=>r.pass).length,`/${B.length}`);
console.log('lane-lost events  baseline', A.reduce((x,r)=>x+r.laneLostEvents,0), ' current', B.reduce((x,r)=>x+r.laneLostEvents,0));
console.log('missed orbs total baseline', A.reduce((x,r)=>x+r.missed.length,0), ' current', B.reduce((x,r)=>x+r.missed.length,0), ' | hits total baseline', A.reduce((x,r)=>x+r.hits,0), ' current', B.reduce((x,r)=>x+r.hits,0));
