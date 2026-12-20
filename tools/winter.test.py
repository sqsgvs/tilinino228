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
      const errors=[];
      const grid=(x,y)=>Math.round(x/pitch)+gridWidth*Math.round(y/pitch);
      const route=field(0,goals[0]);
      function check(x,y){
        if(!legal(0,x,y)||route[grid(x,y)]<0)errors.push('blocked '+[x,y]);
      }
      for(const xy of starts)check(...xy);
      for(const group of Object.values(approaches69))for(const xy of group)check(...xy);
      for(const goal of goals){
        check(goal.x,goal.y);
        const path=field(0,goal);
        for(const [x,y] of starts){
          const p=spot(0,x,y);
          // Walk each route with the production collision resolver.
          for(let n=0;n<1500;n++){
            const i=grid(p.x,p.y),k=path[i];
            if(k<0||k===i)break;
            advance(p,k%gridWidth*pitch-p.x,Math.floor(k/gridWidth)*pitch-p.y);
          }
          if(dist(p,goal)>25||!inSight(p,goal))errors.push('unreachable '+[x,y,goal.x,goal.y,p.x,p.y]);
        }
      }
      for(const [x,y] of [[420,855],[431,599],[493,830],[1119,880],[1014,606],[345,570],[1230,465],[130,780],[1050,445],[1145,812],[655,852],[395,891],[518,904]]){
        if(legal(0,x,y))errors.push('on prop '+[x,y]);
      }
      // Walk through visible doors rather than gaps around the sides.
      for(const [x,y,end] of [[1276,912,790],[1180,550,465],[588,335,241],[192,510,477],[1360,292,205]]){
        const p=spot(0,x,y);
        advance(p,0,end-y);
        if(!legal(0,x,y)||Math.abs(p.y-end)>.01)errors.push('entrance '+[x,y,p.y]);
      }
      if(errors.length)throw Error(errors.join(' / '));
      const a=spot(0,360,360), b=spot(0,360,287);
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
