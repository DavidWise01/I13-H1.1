'use strict';
const test=require('node:test'),assert=require('node:assert/strict');
const f=require('../docs/fibonacci-987.js'),prev=require('../docs/fibonacci-610.js');
const ready=f.run(5,'+',8);
test('preserve 610, append 377 addressed positions, round trip JSON',async()=>{
  const s=await ready;
  assert.deepEqual(s.slots.slice(0,610),(await prev.run(5,'+',8)).slots);
  assert.deepEqual(s.slots.map(r=>Number(r.address)),Array.from({length:987},(_,i)=>i));
  const copy=JSON.parse(JSON.stringify(s));assert.deepEqual(copy,s);
  assert.equal(new Set(s.slots.slice(866,893).map(x=>x.value.join())).size,27);
  assert.deepEqual(f.observe(copy,0,0,4,'known'),f.observe(s,0,0,4,'known'));
});
test('all equal-weight histories reproduce 610, including staged rounding',async()=>{
  const s=await ready;
  for(const [i,row] of prev.expand({slots:s.slots.slice(0,610)}).entries()){
    assert.deepEqual(s.slots[610+i].leaves,row.leaves);
    for(const method of ['final','staged'])assert.deepEqual(f.observe(s,i,13,4,'known',method).readings,
      [row[method],row.aMix,row.aFirst,row.bFirst]);
  }
  assert.deepEqual(s.slots[893+13].value.map(r=>r.unique),[4,16,64,256]);
});
test('27 recipes × 256 histories × two rounding paths, reverse both pairs and their weights',async()=>{
  const s=await ready;
  for(const {value:c} of s.slots.slice(610,866))for(let r=0;r<27;r++){
    const v=f.render(c,r),u=f.render([c[1],c[0],c[3],c[2]],24-r+2*(r%3));
    assert.deepEqual(v,u);
    const [a,b,m]=s.slots[866+r].value;
    const swap=f.render([c[2],c[3],c[0],c[1]],9*f.ratios.indexOf(b)+3*f.ratios.indexOf(a)+2-f.ratios.indexOf(m));
    assert.equal(v.final,swap.final);assert.equal(v.staged,swap.staged);
  }
});
test('cumulative readings, cases and worst ambiguity across rounded outputs',async()=>{
  const s=await ready,totals=s.slots.slice(974,986);
  assert.deepEqual(totals.map(x=>x.value.unique),[1236,3888,5184,6912,108,432,1728,6912,108,405,1701,6876]);
  assert.deepEqual(totals.map(x=>x.value.guaranteed),[4,16,64,256,4,16,64,256,4,13,61,250]);
  assert.deepEqual(totals.map(x=>x.value.worst),[24,4,2,1,24,4,2,1,24,4,3,2]);
  for(const row of totals){
    const scores=s.slots.slice(893,974).filter(r=>r.mode===row.mode).map(r=>r.value[row.readings-1]);
    assert.equal(scores.length,27);
    assert.equal(row.value.unique,scores.reduce((acc,t)=>acc+t.unique,0));
    assert.equal(row.value.worst,Math.max(...scores.map(t=>t.worst)));
  }
});
test('all 13,824 outputs independently separate by one bit and four RGBs',async()=>{
  const s=await ready,seen=new Map();
  for(let i=0;i<256;i++)for(let r=0;r<27;r++)for(const method of ['staged','final']){
    const q=f.observe(s,i,r,4,'bit',method);
    assert.equal(q.info,Number(s.slots[866+r].value[2]==='8:5'));
    const k=JSON.stringify(q);
    if(seen.has(k))assert.equal(seen.get(k),i);
    seen.set(k,i);
  }
});
test('each collision has two histories with opposite final comparisons',async()=>{
  const s=await ready,ties=s.slots[986].value.ties;
  assert.deepEqual(ties.map(t=>t.readings[0]),['#B9B0E1','#BAA5ED','#96C5CC']);
  for(const {readings,sequences} of ties){
    const matches=f.lookup(s,{mode:'hidden',info:null,readings});
    assert.equal(matches.length,2);
    assert.deepEqual(matches.map(t=>s.slots[610+t.sequence].address),sequences);
    for(const info of [0,1]){
      const subset=f.lookup(s,{mode:'bit',info,readings});
      assert.deepEqual(subset,[matches[1-info]]);
      for(const recipe of subset[0].recipes){
        const answer=f.lookup(s,{mode:'known',info:recipe,readings});
        assert.deepEqual(answer,[{sequence:subset[0].sequence,recipes:[recipe]}]);
      }
    }
  }
});
test('bad settings, unavailable inputs and broken control',async()=>{
  const s=await ready;
  assert.throws(()=>f.observe(s,256,0,4,'hidden'),RangeError);
  assert.throws(()=>f.observe(s,0,27,4,'bit'),RangeError);
  assert.throws(()=>f.lookup(s,{mode:'bit',info:2,readings:['#FFFFFF']}),RangeError);
  assert.throws(()=>f.lookup(s,{mode:'hidden',info:0,readings:['#FFFFFF']}),RangeError);
  assert.deepEqual(f.lookup(s,{mode:'hidden',info:null,readings:['#000000']}),[]);
  const missing=await f.run(5,'+',8,[]);assert.equal(missing.status,'HOLD');assert.deepEqual(missing.slots,[]);
  const state=structuredClone(s);state.slots.length=610;state.slots[243].value.final='#000000';
  assert.throws(()=>f.extend(state),RangeError);
});
