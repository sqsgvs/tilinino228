// Run with node tools/voice.test.js. No browser, microphone or network required.
const assert=require('node:assert/strict');
const html=require('node:fs').readFileSync(__dirname+'/../toys/among/index.html','utf8');
const start=html.indexOf('function range(id){',html.indexOf('const voice66='));
assert(start>0);
const {runInNewContext}=require('node:vm');
const me={x:0,floor:0},other={x:30,floor:0};
const game={phase:'play',ids:['self','other'],dead:{}};
const state={me,players:{other},myId:'self',document:{hidden:false},joined:true,
 run:null,session:{},world:game,myState:{},at:()=>other,dist:(p,q)=>Math.abs(p.x-q.x),
 roomName:p=>p.room,inSight:()=>true,sight58:()=>0,
 smooth61:t=>Math.max(0,Math.min(1,t))};
const level=runInNewContext(html.slice(start,html.indexOf('function mix(',start))+';()=>range("other")',state);
assert.equal(level(),1);
state.run={};
assert.equal(level(),1);
other.x=165;
assert(level()>0&&level()<1);
other.x=30;other.room='kitchen';
assert(level()<0&&Math.abs(level())<.4);
other.x=300;assert.equal(level(),0);
other.floor=1;other.x=30;assert.equal(level(),0);
game.phase='meet';assert.equal(level(),1);
game.dead.self='out';assert.equal(level(),0);
game.phase='play';assert.equal(level(),0);
game.dead.other='vote';assert.equal(level(),1);
state.document.hidden=true;assert.equal(level(),0);
// Each relay packet must decode independently, even after a dropped packet.
const codec=runInNewContext(html.slice(html.indexOf('const rate=8000,frame='),html.indexOf('let capture=null,force='))+';codec');
const tone=Float32Array.from({length:1200},(_,i)=>.3*Math.sin(i*Math.PI/10));
const block=codec(tone,false);
assert.equal(block.length,600);
const decoded=codec(block,true);
assert.equal(decoded.length,tone.length);
assert(Math.sqrt(decoded.reduce((sum,v,i)=>sum+(v-tone[i])**2,0)/tone.length)<.04);
assert.deepEqual(codec(codec(new Float32Array(1200),false),true).every(v=>Math.abs(v)<.005),true);
console.log('OK');
