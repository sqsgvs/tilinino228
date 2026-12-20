const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/../toys/among/index.html','utf8');
const code=html.slice(html.indexOf('const brain64='),html.indexOf('function practiceTick('));
const names={a:'Коля',b:'Бот 2',c:'Бот 1',d:'Бот 3'};
const w={round:1,phase:'meet',until:60000,chat:[],discuss:0};
const d={pub:w,personal:{c:{teamMates:[],role:'crew'}},votes:{}};
const context={setTimeout,clearTimeout,AbortController,pointName:id=>names[id],living:()=>Object.keys(names),alive:()=>true,botId:k=>k!=='a',clock:()=>1000,liveDirector:()=>d,cfg:{talk:0},teamOf:()=>0,act:(d,id,a,v)=>{if(a==='vote')d.votes[id]=v;else w.chat.push({msg:v,id})}};
vm.runInNewContext(code,context);
for(const [msg,type] of [['Бот 2 убил','accuse'],
 ['Схуяли это я убийца? Бот 2 подтвердит.','other'],
 ['Бот 2 его захуярил в столовой','accuse'],
 ['Бот 2 не грохнул его','clear'],['Бот 2, где был?','where'],['Бот 2 не убийца','clear'],['Бот 2 был со мной','clear'],['Бот 2 не убил','clear'],['Кто убил Бот 2?','other']]){
 assert.equal(context.read64(w,{msg}).type,type,msg)
}
function vote(ids){
 d.votes={};delete d.mem64;
 const m=context.memory64(d,'c');m.bold=.45;m.spoken=3;
 w.chat=ids.map(id=>({id,msg:'Бот 2 убил'}));
 context.discuss61(d,w,'c',15000);
 return d.votes.c
}
assert.equal(vote(['a']),vote(['a','a','a']));
assert.equal(vote(['a','d']),'b');
assert.equal(vote([]),'skip');
async function checkBridge(){
 let prompt='';
 context.LanguageModel={availability:async()=>'available',create:async()=>({clone:async()=>({prompt:async s=>{prompt=s;return 'Я подозреваю @!'},destroy(){}})})};
 await context.warm64();
 context.speak64(d,w,'c',{focus:'b',round:1},'Подозреваю @.',1000);
 await new Promise(resolve=>setTimeout(resolve,10));
 assert(!prompt.includes('Бот 2')&&prompt.includes('@'));
 assert.equal(w.chat[0].msg,'Я подозреваю Бот 2!');
 console.log('OK')
}
checkBridge().catch(e=>{console.error(e);process.exitCode=1})
