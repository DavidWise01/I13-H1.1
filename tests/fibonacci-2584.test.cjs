'use strict';
const test=require('node:test'),assert=require('node:assert/strict');
const f=require('../docs/fibonacci-2584.js'),jane=require('../docs/fibonacci-1597.js');
const ready=f.run(5,'+',8);
test('1597 positions preserved, 987 additions, all addresses and JSON readback',async()=>{
  const s=await ready;
  assert.deepEqual(s.slots.slice(0,1597),(await jane.run(5,'+',8)).slots);
  assert.deepEqual(s.slots.map(r=>Number(r.address)),Array.from({length:2584},(_,i)=>i));
  const restored=JSON.parse(JSON.stringify(s));assert.deepEqual(restored,s);
  const o={final:'#C2B5BD'};
  assert.deepEqual(f.next(restored,o),f.next(s,o));
});
test('closed-form rotations, norm preservation and sign recovery',()=>{
  for(let i=0;i<16;i++){
    const {signs,vectors,readings}=f.trace(i),[a,b,c,d]=signs;
    assert.deepEqual(vectors,[[-2*a,a,3],[-2*a,-3*b,a*b],[3*b*c,-2*a*c,a*b],[3*b*c,-a*b*d,-2*a*c*d]]);
    for(const v of vectors)assert.equal(v.reduce((sum,x)=>sum+x*x,0),14);
    const [x,y]=readings[1],[u,v]=readings[3];
    assert.deepEqual([-x,-y,-y*u,-x*y*v],signs);
    assert.deepEqual(f.polarity({2:readings[1],4:readings[3]}).patterns,[i]);
  }
});
test('check all 16 subsets, including the unique sufficient pair',async()=>{
  const s=await ready,distinct=[1,2,4,4,4,8,8,8,4,8,16,16,8,16,16,16];
  for(let mask=0;mask<16;mask++){
    const record=s.slots[1613+mask].value;
    assert.equal(record.distinct,distinct[mask]);assert.equal(record.worst,16/distinct[mask]);
    for(let p=0;p<16;p++){
      const seen={},row=f.trace(p);
      for(let t=1;t<=4;t++)if(mask&(1<<(t-1)))seen[t]=row.readings[t-1];
      const a=f.polarity(seen);
      assert.ok(a.patterns.includes(p));assert.equal(a.patterns.length,record.worst);
      if(a.ask!==null)assert.ok(!(a.ask in seen));
    }
  }
  assert.deepEqual(s.slots[2580].value.filter(t=>t.length===2),[[2,4]]);
  assert.ok(s.slots[2581].value.every(r=>r.join()==='4,2'));
});
test('4,096 distinct ordered operator tuples point to the original light/shadow slots',async()=>{
  const s=await ready,all=new Set();
  for(let i=0;i<256;i++)for(let p=0;p<16;p++){
    const ids=f.operators(s,i,p);all.add(ids.join());
    assert.deepEqual(s.slots[1629+i].value[p],ids);
    ids.forEach((id,j)=>{
      const name=s.slots[Number(s.slots[610+i].leaves[j])].label;
      assert.equal(s.slots[Number(id)].label,name+(p&(8>>j)?' Shadow':' Light'));
    });
  }
  assert.equal(all.size,4096);
});
test('replay all 221,184 signed renderings from observations only',async()=>{
  const s=await ready;
  let correct=0,total=0,worst=0;
  for(let i=0;i<256;i++)for(let r=0;r<27;r++)for(const method of ['final','staged']){
    const raw=f.sample(s,i,r,method,0).identity,seen={final:raw.final};
    let a=f.next(s,seen);
    while(a.ask&&!a.ask.startsWith('turn')){
      assert.ok(!Object.hasOwn(seen,a.ask));seen[a.ask]=raw[a.ask];a=f.next(s,seen);
    }
    assert.equal(a.count,16);assert.equal(a.ask,'turn4');
    for(let p=0;p<16;p++){
      const sample=f.sample(s,i,r,method,p);
      assert.deepEqual(sample.identity,raw);
      const end={4:sample.turns[3]},partial=f.next(s,seen,end);
      assert.equal(partial.count,4);assert.equal(partial.ask,'turn2');assert.equal(partial.answer,null);
      const solved=f.next(s,seen,{...end,2:sample.turns[1]});
      assert.equal(solved.status,'UNIQUE');assert.equal(solved.ask,null);
      assert.deepEqual(solved.answer,s.slots[1629+i].value[p]);correct++;
      const cost=Object.keys(seen).length+2;
      total+=cost;worst=Math.max(worst,cost);
    }
  }
  assert.equal(correct,221184);assert.equal(total,1147008);assert.equal(worst,6);
  const colors=s.slots.slice(1885,2579).map(x=>x.value);
  assert.equal(new Set(colors.map(x=>x.rgb)).size,694);
  assert.equal(colors.reduce((n,row)=>n+row.signed,0),correct);
  assert.equal(colors.reduce((n,row)=>n+row.reads,0),total);
});
test('impossible observations, bad input, missing records and upstream HOLD',async()=>{
  const s=await ready;
  for(const [rgb,turns] of [['#000000',{}],['#C2B5BD',{1:[1,1]}],['#C2B5BD',{1:[1,-1],2:[-1,1]}]]){
    const a=f.next(s,{final:rgb},turns);assert.equal(a.status,'NONE');assert.equal(a.ask,null);assert.equal(a.answer,null);
  }
  for(const invalid of [{1:[1,0]},{2:[-1]},{5:[-1,1]},{1:[1,1,1]},null])assert.throws(()=>f.polarity(invalid),RangeError);
  assert.throws(()=>f.trace(16),RangeError);
  assert.throws(()=>f.extend({slots:[{}]}),RangeError);
  const h=await f.run(5,'+',8,[]);assert.equal(h.status,'HOLD');assert.deepEqual(h.slots,[]);
});
