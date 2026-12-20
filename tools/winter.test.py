"""Local map regression checks. Run with Python Playwright and Chromium."""
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright

game = (Path(__file__).resolve().parents[1] / "toys/among/index.html")
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=which('chromium'))
    page = browser.new_page()
    url = "http://localhost/index.html"
    page.route(url, lambda route: route.fulfill(path=game))
    page.goto(url)
    page.wait_for_selector('#boot.hidden', state='attached')
    page.evaluate("""async () => {
      await Promise.all([art68.decode(), items68.decode(), scenes68.decode()]);
      choose68(true);
      terrain.push(buildYard68());
      if (stairs.length || starts.length !== 10 || errands.length !== 10) throw Error('roster');
      const goals = errands.flat().concat([spot(0,...bell)], tunnels[0].map(a=>spot(0,...a)));
      for (const goal of goals) {
        const path = field(0,goal);
        for (const [x,y] of starts) {
          const key = Math.round(x/pitch)+gridWidth*Math.round(y/pitch);
          if (!legal(0,x,y) || !legal(0,goal.x,goal.y) || path[key]<0)
            throw Error([x,y,'cannot reach',goal.x,goal.y]);
        }
      }
      const a=spot(0,360,338), b=spot(0,360,265);
      if (inSight(a,b) || sight58(a,b)) throw Error('vision through fence');
      advance(a,0,-73);
      if (a.y<330) throw Error('walk through fence');
      fly58(a,0,-73);
      if (a.y>=304) throw Error('ghost blocked');
      choose68(false);
      terrain.length=0;
      terrain.push(buildFloor(0),buildFloor(1));
      if (stairs.length!==3 || errands.length<11 || !legal(0,...starts[0])) throw Error('house');
    }""")
    browser.close()
    print('OK')
