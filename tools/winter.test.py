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
    page.goto(url, timeout=90000)
    page.wait_for_selector('#boot.hidden', state='attached')
    page.evaluate("""async () => {
      await Promise.all([sheet72.decode(), ...atlas70.map(img=>img.decode()), items68.decode(), scenes68.decode()]);
      choose68(true);
      terrain.push(buildYard68());
      if (stairs.length || starts.length !== 10 || errands.length !== 16) throw Error('roster');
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
        workshop:[[208,180],[314,177],[64,131],[342,78],[290,256],[192,386],[304,463]],
        party:[[275,612],[220,744],[285,812],[418,870],[503,900],[661,864],[571,836],[427,633]],
        trails:[[450,461],[673,531],[941,833],[1036,725],[1018,483],[1127,819],[912,209]]
      };
      for(const [area,points] of Object.entries(blocked)){
        for(const [x,y] of points)if(legal(0,x,y))errors.push(area+' on prop '+[x,y]);
      }
      // Follow each path in both directions along the centre and two
      // edges. A one-pixel gap should never qualify as a working path.
      function lane(x,y,u,v,margin){
        const d=Math.hypot(u-x,v-y);
        for(let offset=-margin;offset<=margin;offset+=margin){
          const dx=(v-y)*offset/d,dy=(x-u)*offset/d;
          const p=spot(0,x+dx,y+dy);
          check(p.x,p.y);check(u+dx,v+dy);
          advance(p,u-x,v-y);
          if(Math.hypot(p.x-u-dx,p.y-v-dy)>.01)errors.push('passage '+[x,y,offset,p.x,p.y]);
          advance(p,x-u,y-v);
          if(Math.hypot(p.x-x-dx,p.y-y-dy)>.01)errors.push('return '+[x,y,offset,p.x,p.y]);
        }
      }
      for(const path of [
        [1276,912,1276,738,14],[1176,540,1176,462,22],[654,315,654,161,29],
        [115,510,115,388,9],[272,510,272,385,9],[1323,282,1323,164,16],
        [105,219,394,219,13],[970,335,970,434,15],[1070,283,1390,283,16],
        [1425,609,1425,838,12],[539,309,701,309,16],[244,513,331,513,13],
        [1044,537,1363,537,12],[328,938,585,938,7],[110,74,110,223,14],
        [1092,880,1324,880,14],
        // Workshop, crossing north of the Christmas tree, and its west side
        [116,82,290,82,13],[275,519,275,565,14],[167,614,167,697,12],
        [143,732,143,819,10],[248,509,355,509,13],
        // Centre trail, the two gates, along the gazebo and past the sauna
        [624,339,624,740,14],[472,701,641,701,18],[882,878,1133,878,11],
        [1189,910,1352,910,17],[917,526,917,779,13],[1321,296,1321,518,11],
        [713,305,953,305,11],[966,291,966,384,13],[383,304,383,471,14],
        [780,449,908,449,11],[1054,535,1338,535,13]
      ])lane(...path);
      // Actual turns around the workshop and through each side of the tree.
      for(const points of [[[197,85],[111,85],[111,220],[390,220],[390,342]],
        [[165,620],[165,692],[141,692],[141,825],[222,825]],
        [[678,309],[622,309],[622,700],[464,700],[464,726]],
        [[1424,550],[1424,881],[1276,881],[1276,752]]]){
        const p=spot(0,...points[0]);
        for(const [x,y] of points.slice(1)){
          advance(p,x-p.x,y-p.y);
          if(Math.hypot(p.x-x,p.y-y)>.01)errors.push('turn '+[x,y,p.x,p.y]);
        }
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
      const fence=spot(0,936,888),otherSide=spot(0,936,750);
      if(!legal(0,936,888)||!legal(0,936,750)||inSight(fence,otherSide))throw Error('fence sight');
      advance(fence,0,-138);
      if(fence.y<846)throw Error('walk through fence');
      fly58(fence,0,-138);
      if(fence.y>=765)throw Error('ghost blocked');
      // The visual fog must agree with the distance cutoff and cover
      // actors behind the fence, without hiding the inside of a building.
      const surface=document.createElement('canvas');
      surface.width=700;surface.height=320;
      const ctx=surface.getContext('2d',{willReadFrequently:true});
      function fogAt(x,y){
        ctx.clearRect(0,0,700,320);
        ctx.save();ctx.translate(350-x,160-y);
        dusk71(ctx,spot(0,x,y),x-350,y-160,700,320);
        ctx.restore();
        return (u,v)=>ctx.getImageData(350+u-x,160+v-y,1,1).data[3]
      }
      const outdoor=fogAt(936,888);
      if(outdoor(936,888)>12||outdoor(936,754)<115||outdoor(1194,888)<135)throw Error('outdoor shadow');
      const indoor=fogAt(650,179);
      if(indoor(650,91)>32||indoor(650,242)>32)throw Error('dark room');
      if(fogAt(190,673)(269,697)>40||fogAt(129,84)(212,156)>40)throw Error('shadow on task');
      const hidden=spot(0,936,750);
      hidden.alpha58=1;hidden.seen58=100;
      if(visible58(spot(0,936,888),hidden,115)!==0)throw Error('visible after leaving sight');
      const scenery=terrain[0].objects;
      const pens=scenery.filter(o=>o.id==='fence'&&o.y>0&&o.y<930);
      for(const a of pens)for(const b of pens){
        if(b.x<=a.x||b.x>a.x+a.w||Math.abs(a.y-b.y)>90)continue;
        if(a.y!==b.y||a.h!==b.h||Math.abs(b.x-a.x-.79*a.w)>.1)throw Error('misaligned fence');
      }
      for(const a of scenery.filter(o=>o.id==='holly')){
        for(const b of scenery.filter(o=>['fence','gate','lamp','wood','bench'].includes(o.id))){
          if(a.x<b.x+b.w&&a.x+a.w>b.x&&a.y<b.y+b.h&&a.y+a.h>b.y)throw Error('shrub over '+b.id+' at '+[a.x,a.y]);
        }
      }
      // Exercise the new interactions with a known shuffle order. The
      // production deck is shuffled independently each time a task opens.
      if(normalizeRules({winter:true,tasks:16}).tasks!==16 ||
         normalizeRules({winter:false,tasks:16}).tasks!==10)throw Error('task limits');
      const screen72=document.createElement('canvas');
      screen72.width=720;screen72.height=600;
      const paint=screen72.getContext('2d'),randomOrder=shuffled;
      for(const id of ['bird','mail','mittens','pump','power','grill']){
        let count=0,game;
        try{
          shuffled=list=>list.slice();
          game=dinerJob72(id,paint,()=>count++);
        }finally{shuffled=randomOrder}
        const gesture=(x,y,u=x,v=y)=>{
          game.press({x,y},count);game.move({x:u,y:v});game.release({x:u,y:v});
          game.draw(count,performance.now());
        };
        game.draw(0,performance.now());
        if(id==='bird')gesture(359,478);
        if(id==='mail')gesture(360,452,360,238);
        if(id==='power')gesture(140,173,580,293);
        if(id==='pump')gesture(536,207,536,245);
        if(count)throw Error('false completion '+id);
        for(let i=0;i<total72[id];i++){
          if(id==='bird')gesture(148+211*i,478);
          if(id==='mail')gesture(360,452,148+212*i,238);
          if(id==='mittens'){gesture(126+156*i,249);gesture(126+156*i,454)}
          if(id==='power')gesture(140,173+120*i,580,173+120*i);
          if(id==='pump'){
            if(i)gesture(536,484,536,207);
            gesture(536,207,536,484);
          }
          if(id==='grill'){
            await new Promise(resolve=>setTimeout(resolve,630));
            gesture(157+135*i,255);
          }
          if(count!==i+1)throw Error('missed gesture '+id+' '+i);
        }
      }
      choose68(false);
      terrain.length=0;
      terrain.push(buildFloor(0),buildFloor(1));
      if (stairs.length!==3 || errands.length<11 || !legal(0,...starts[0])) throw Error('house');
    }""")
    browser.close()
    print('OK')
