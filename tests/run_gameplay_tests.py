"""Headless gameplay regression test: level bots, vibration timing, 5 practice drills, Endless dive.
Usage: python3 tests/run_gameplay_tests.py   (needs: pip install playwright; a Chrome/Chromium; CHROME_PATH env optional)
Software rendering is slow and bots are timing-sensitive: run on an otherwise idle machine."""
import asyncio, os, pathlib, sys
ROOT=pathlib.Path(__file__).resolve().parent.parent
GAME=(ROOT/'index.html').as_uri()
CHROME=os.environ.get('CHROME_PATH') or ('/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None)   # None = Playwright's bundled Chromium
from playwright.async_api import async_playwright
STUB="""
window.__v=[];
navigator.vibrate=function(p){
  let tl=null, early=false, pend=false;
  if(window.TB && TB.state==='playing'){const L=TB.L, n=TB.clock(), lane=TB.lane;
    const tr=e=>e.travel||L.travel; const rocks=L.ev.filter(e=>e.type==='rock'&&e.lanes[0]===lane&&e.t+tr(e)>=n-0.06).sort((a,b)=>(a.t+tr(a))-(b.t+tr(b)));
    if(rocks.length) tl=rocks[0].t+tr(rocks[0])-n; }
  window.__v.push({d:p,tl}); return true;};
"""
BOT="""(i)=>{const L=TB.LEVELS[i];const tick=()=>{if(TB.state==='result')return;
  if(TB.state==='playing'){const n=TB.clock();const m=L.meta.find(m=>m.A>n-0.05);
    if(m){const t=m.safeSet.slice().sort((a,b)=>Math.abs(a-TB.lane)-Math.abs(b-TB.lane))[0];
      const need=0.15+0.12*Math.abs(t-TB.lane);if(m.A-n<=Math.max(need,0.55)&&TB.lane!==t)TB.setLane(TB.lane+Math.sign(t-TB.lane));}}
  setTimeout(tick,25);};tick();}"""
# Software (SwiftShader) rendering is only ~3 fps at phone size, which makes a timing bot miss rewards for reasons unrelated to the game.
# So the bot tests use a small viewport (more fps) and a slowed game clock (ts<1) so each frame is a small slice of game time.
VW,VH=int(os.environ.get('VW',200)),int(os.environ.get('VH',400)); TS=os.environ.get('TS','0.6')
ONLY=os.environ.get('ONLY','0,1,2,3,4,5,drills').split(',')   # e.g. ONLY=3,4 runs two levels; split the list to run parts side by side
THEME=int(os.environ.get('THEME',0))                              # which world the practice drills run in: 0 the deep, 1 the snow road
async def newpage(b,url):
    pg=await b.new_page(viewport={'width':VW,'height':VH},has_touch=True)
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
    await pg.add_init_script(STUB+f"localStorage.setItem('ld1-settings',JSON.stringify({{speech:true,theme:{THEME}}}));"); await pg.goto(url); return pg,errs
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        for i in [int(x) for x in ONLY if x.isdigit()]:
            pg,errs=await newpage(b,GAME+'?fast&ts='+TS)
            if i==0: print('validate',await pg.evaluate("TB.LEVELS.map(L=>TB.validate(L))"))
            await pg.evaluate(f"TB.begin({i})"); await pg.evaluate(BOT,i)
            await pg.wait_for_function("TB.state==='result'",timeout=400000)
            v=[x for x in await pg.evaluate("window.__v") if x['d']>0]
            pulses=[x for x in v if x['d']<600]; early=[x for x in pulses if x['tl'] is None or x['tl']>1.3]
            print(f'L{i+1}',await pg.evaluate("JSON.stringify(TB.G)"),'pulses',len(pulses),'earlier-than-1.2s or none-in-lane',len(early),'max time-to-impact at first pulse',max([x['tl'] for x in pulses if x['tl']] or [0]).__round__(2),'errors',errs)
            await pg.close()
        if 'drills' not in ONLY: await b.close(); return
        # practice drills
        pg,errs=await newpage(b,GAME+'?fast&ts='+TS)
        await pg.click('#m-practice'); print('drills',await pg.evaluate("[...document.querySelectorAll('#drills .card')].map(b=>b.getAttribute('aria-label'))"))
                # lanes drill
        await pg.click('#drills .card >> nth=0'); await pg.wait_for_function("TB.state==='playing'")
        for _ in range(3): await pg.click('#b-left')
        await pg.click('#b-right'); await pg.click('#b-right'); await pg.click('#b-right'); await pg.click('#b-right')
        print('lanes drill lane',await pg.evaluate("TB.lane"),'state',await pg.evaluate("TB.state"))
        await pg.click('#b-pause'); await pg.click('#b-quit'); await pg.wait_for_function("document.body.dataset.screen==='practice'"); print('after quit visible practice?',await pg.evaluate("!document.getElementById('practice').hidden"))
        # orbs drill with a follower bot
        await pg.click('#drills .card >> nth=1')
        await pg.evaluate("""()=>{const tick=()=>{ if(!TB.practice) return; if(TB.state==='playing'){
            const g=TB.objs.filter(o=>!o.done&&o.e.type==='glow').map(o=>({l:o.e.lanes[0],top:o.c})).sort((a,b)=>b.top-a.top)[0];
            if(g && g.l!==TB.lane) TB.setLane(TB.lane+Math.sign(g.l-TB.lane)); } setTimeout(tick,120);}; tick();}""")
        await pg.wait_for_function("!TB.practice",timeout=300000)
        print('orbs drill done; back on practice menu',await pg.evaluate("!document.getElementById('practice').hidden"),'| log:',await pg.inner_text('#log'))
        # danger drill with dodger bot
        await pg.click('#drills .card >> nth=2')
        await pg.evaluate("""()=>{const tick=()=>{ if(!TB.practice) return; if(TB.state==='playing'){
            const near=TB.objs.find(o=>!o.done&&o.e.type==='rock'&&o.e.lanes[0]===TB.lane&&o.c>0.7);
            if(near) TB.setLane(TB.lane===0?1:TB.lane-1); } setTimeout(tick,60);}; tick();}""")
        await pg.wait_for_function("!TB.practice",timeout=300000)
        print('danger drill:',await pg.inner_text('#log'))
        await pg.click('#drills .card >> nth=3')
        await pg.evaluate("""()=>{const L=TB.L;const tick=()=>{if(!TB.practice)return;if(TB.state==='playing'){const n=TB.clock();const m=L.meta.find(m=>m.A>n-0.05);
          if(m){const t=m.safeSet.slice().sort((a,b)=>Math.abs(a-TB.lane)-Math.abs(b-TB.lane))[0];if(m.A-n<=0.6&&TB.lane!==t)TB.setLane(TB.lane+Math.sign(t-TB.lane));}}setTimeout(tick,25);};tick();}""")
        await pg.wait_for_function("!TB.practice",timeout=300000)
        print('together:',await pg.inner_text('#log'))
        # endless dive: perfect for ~45 game-seconds, then hands off until 5 hits end it
        await pg.click('#drills .card >> nth=4')
        await pg.evaluate("""()=>{const L=TB.L;const tick=()=>{if(!TB.practice)return;if(TB.state==='playing'){const n=TB.clock();
          if(n<45){const m=L.meta.find(m=>m.A>n-0.05);if(m){const t=m.safeSet.slice().sort((a,b)=>Math.abs(a-TB.lane)-Math.abs(b-TB.lane))[0];if(m.A-n<=0.6&&TB.lane!==t)TB.setLane(TB.lane+Math.sign(t-TB.lane));}}}setTimeout(tick,25);};tick();}""")
        await pg.wait_for_function("!TB.practice",timeout=900000)
        print('dive:',await pg.inner_text('#log'),'| DIVE',await pg.evaluate("JSON.stringify(TB.DIVE)"),'| card',await pg.evaluate("document.querySelector('#drills .card.extra').getAttribute('aria-label')"),'| validate dive',len(await pg.evaluate("TB.validate(Object.assign({}, TB.diveLevel(), {travel:0}))")),'| errors',errs)
        await b.close()
asyncio.run(main())
