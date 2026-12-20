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
console.log('OK');
