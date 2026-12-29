'use strict';
const test=require('node:test'),assert=require('node:assert/strict');
const f=require('../docs/fibonacci-144.js'),prior=require('../docs/fibonacci-89.js');
test('all unordered pairs with repetition, 89 preserved positions and 55 new ones',async()=>{
  const prev=await prior.run(5,'+',8),original=structuredClone(prev),state=f.extend(prev);
  assert.deepEqual(prev,original);assert.deepEqual(state.slots.slice(0,89),original.slots);
  assert.deepEqual(state.slots.map(s=>Number(s.address)),Array.from({length:144},(_,i)=>i));
  const rows=state.slots.slice(89),inputs=f.palette(state);
  assert.equal(inputs.length,10);
  const expected=new Set(inputs.flatMap(a=>inputs.map(b=>[a.address,b.address].sort().join())));
  for(const r of rows){
    assert.ok(expected.delete(r.source.slice().sort().join()));
    const [a,b]=r.source.map(p=>inputs.find(s=>s.address===p));
    assert.equal(r.staged,prior.mix(a.rgb,b.rgb));
    assert.equal(r.staged,prior.mix(b.rgb,a.rgb));
    if(a===b)assert.equal(r.value,a.rgb);
    assert.equal(r.shares.reduce((a,b)=>a+b),4);
  }
  assert.equal(expected.size,0);
  assert.equal(rows.filter(r=>r.source[0]===r.source[1]).length,10);
  assert.deepEqual(JSON.parse(JSON.stringify(state)),state);
});
test('enumerate every four-share composition independently',async()=>{
  const {classes,summary}=f.analyze(await f.run(5,'+',8));
  const counts=new Set();
  for(let a=0;a<=4;a++)for(let b=0;b<=4-a;b++)for(let c=0;c<=4-a-b;c++)
    counts.add([a,b,c,4-a-b-c].join());
  for(const group of classes){
    assert.ok(counts.delete(group[0].shares.join()));
    assert.equal(new Set(group.map(r=>r.value)).size,1);
  }
  assert.equal(counts.size,0);
  assert.deepEqual([1,2,3].map(n=>classes.filter(g=>g.length===n).length),[16,18,1]);
  assert.deepEqual(summary,{paths:55,compositions:35,finalColors:35,stagedColors:40,changed:20,split:5,maxChannelChange:1});
});
test('five split compositions and the three paths with equal shares',async()=>{
  const {classes}=f.analyze(await f.run(1,'|',1));
  const split=classes.filter(g=>new Set(g.map(r=>r.staged)).size>1);
  assert.deepEqual(split.map(g=>g.map(r=>r.address)),[
    ['0x67','0x7E'],['0x6E','0x83'],['0x70','0x85'],['0x75','0x88'],['0x76','0x89']]);
  assert.deepEqual(split[0].map(r=>[r.value,r.staged,r.delta]),[
    ['#CDACC6','#CDACC6',[0,0,0]],['#CDACC6','#CEADC6',[1,1,0]]]);
  const equal=classes.find(g=>g.length===3);
  assert.deepEqual(equal.map(r=>r.address),['0x80','0x84','0x87']);
  for(const r of equal){
    assert.deepEqual(r.shares,[1,1,1,1]);assert.equal(r.value,'#C2B5BD');assert.equal(r.staged,'#C2B6BD');
  }
});
test('palette stays independent of arithmetic, held division and missing witnesses remain distinct',async()=>{
  const base=(await f.run(5,'+',8)).slots.slice(89);
  for(const args of [[1,'-',1],[1,'|',1],[2,'*',7],[8,'/',0]]){
    const s=await f.run(...args);assert.deepEqual(s.slots.slice(89),base);
    assert.equal(s.status,args[1]==='/'?'HOLD':'READY');
  }
  const empty=await f.run(5,'+',8,[]);
  assert.equal(empty.status,'HOLD');assert.deepEqual(empty.slots,[]);
  const prev=await prior.run(5,'+',8);
  prev.slots[83].value='#000000';assert.throws(()=>f.extend(prev),RangeError);
  assert.throws(()=>f.extend({slots:[{}]}),RangeError);
});
