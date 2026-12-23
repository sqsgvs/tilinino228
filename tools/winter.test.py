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
      await Promise.all([...atlas70.map(img=>img.decode()), items68.decode(), scenes68.decode()]);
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
      for(const group of Object.values(approaches70))for(const xy of group)check(...xy);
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
      // The hit mask must reject the same visible landmarks even when
      // approached from the back, e.g. the samovar and pond reeds.
      const blocked={
        veranda:[[800,144],[746,190],[545,164],[477,229],[825,234],[690,81]],
        pond:[[1128,74],[1084,156],[1197,180],[1220,170],[1268,225],[1407,143],[1285,222],[1362,222]],
        sauna:[[1118,406],[1247,458],[1220,430],[1150,328],[1102,498],[1290,374],[1357,412]],
        gazebo:[[1171,705],[1184,781],[1382,752],[1210,720],[1331,741],[1271,668],[1217,805]],
        workshop:[[208,180],[314,177],[113,120],[368,62],[290,256],[192,386],[304,463]],
        party:[[275,612],[220,744],[285,812],[418,870],[503,900],[661,864],[571,836],[427,633]],
        trails:[[450,461],[673,531],[881,833],[1036,725],[972,483],[1117,819],[912,209]]
      };
      for(const [area,points] of Object.entries(blocked)){
        for(const [x,y] of points)if(legal(0,x,y))errors.push(area+' on prop '+[x,y]);
      }
      // Walk all the way through each opening, including the ice inlet.
      // Test return paths too; anchors alone cannot catch inaccessible lanes.
      for(const [x,y,u,v] of [
        [1276,912,1276,738],[1176,540,1176,462],[654,315,654,161],
        [115,510,115,388],[272,510,272,385],[1307,282,1307,164],[1323,282,1323,164],[1339,282,1339,164],
        [205,224,393,224],[970,335,970,434],[1070,283,1390,283],
        [1421,609,1421,838],[539,309,701,309],[244,513,331,513],
        [1044,537,1363,537],[328,938,585,938],[94,183,94,223],
        [1092,896,1324,896]
      ]){
        check(x,y);check(u,v);
        const p=spot(0,x,y);
        advance(p,u-x,v-y);
        if(Math.hypot(p.x-u,p.y-v)>.01)errors.push('passage '+[x,y,p.x,p.y]);
        advance(p,x-u,y-v);
        if(Math.hypot(p.x-x,p.y-y)>.01)errors.push('return '+[x,y,p.x,p.y]);
      }
      for(const [j] of errands){
        const o=terrain[0].jobs.get(j.game);
        if(!o||!atJob(spot(0,j.x,j.y),j))errors.push('job '+j.game);
        const c=outline70(o),g=c.getContext('2d'),data=g.getImageData(0,0,c.width,c.height).data;
        let n=0;
        for(let i=3;i<data.length;i+=4)if(data[i]>128)n++;
        if(n<100||n>c.height*c.width*.39)errors.push('outline '+j.game);
      }
      if(errors.length)throw Error(errors.join(' / '));
      // Opaque walls hide players even though the artwork stays lit.
      const a=spot(0,650,160), b=spot(0,650,310);
      if(!inSight(a,b)||!sight58(a,b))throw Error('sight through open stairs');
      const west=spot(0,113,220),east=spot(0,290,220);
      if(!inSight(west,east))throw Error('blocked workshop path');
      const porch=spot(0,684,181),snow=spot(0,786,303);
      if (inSight(porch,snow) || sight58(porch,snow))throw Error('vision through rail');
      const fence=spot(0,884,888),otherSide=spot(0,884,765);
      if(!legal(0,884,888)||!legal(0,884,765)||inSight(fence,otherSide))throw Error('fence sight');
      advance(fence,0,-123);
      if(fence.y<850)throw Error('walk through fence');
      fly58(fence,0,-123);
      if(fence.y>=765)throw Error('ghost blocked');
      choose68(false);
      terrain.length=0;
      terrain.push(buildFloor(0),buildFloor(1));
      if (stairs.length!==3 || errands.length<11 || !legal(0,...starts[0])) throw Error('house');
    }""")
    browser.close()
    print('OK')
