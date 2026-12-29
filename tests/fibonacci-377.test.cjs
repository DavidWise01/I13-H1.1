'use strict';
const test=require('node:test'),assert=require('node:assert/strict');
const old=require('../docs/fibonacci-233.js'),f=require('../docs/fibonacci-377.js');
const ready=f.run(5,'+',8);
test('233 unchanged + ten inputs + 100 orders + 33 ambiguity checks + summary',async()=>{
  const s=await ready,base=await old.run(5,'+',8);
  assert.deepEqual(s.slots.slice(0,233),base.slots);
  assert.deepEqual(s.slots.map(r=>Number(r.address)),Array.from({length:377},(_,i)=>i));
  const histories=s.slots.slice(243,343);
  assert.equal(new Set(histories.map(t=>t.source.join())).size,100);
  assert.equal(new Set(histories.map(t=>t.path)).size,55);
  assert.equal(histories.filter(t=>t.source[0]===t.source[1]).length,10);
  for(const t of histories){
    const [a,b]=t.source.map(k=>s.slots[Number(k)]);
    const p=s.slots[Number(t.path)];
    assert.deepEqual([a.source,b.source].sort(),p.source);
    assert.deepEqual(t.value,{first:a.value,final:p.value,staged:p.staged});
  }
  for(const item of s.slots.slice(343,376)){
    assert.ok(item.value.resolved);
    assert.ok(item.value.paths>1);
    assert.equal(item.value.paths,s.slots[Number(item.source)].value.length);
  }
  assert.deepEqual(JSON.parse(JSON.stringify(s)),s);
});
test('both observations recover every ordered path but the endpoint alone recovers four',async()=>{
  const s=await ready;
  for(const mode of ['final','staged']){
    for(const tolerance of [0,1,4]){
      let unique=0;
      for(const t of s.slots.slice(243,343)){
        const last=t.value[mode],first=t.value.first;
        const end=f.lookup(s,{last,mode,tolerance});
        if(end.status==='UNIQUE')unique++;
        assert.ok(end.paths.includes(t.path));
        for(const m of [mode,'unknown']){
          const exact=f.lookup(s,{last,first,mode:m,tolerance});
          assert.deepEqual(exact.matches.map(x=>x.address),[t.address]);
        }
      }
      assert.equal(unique,4);
    }
  }
});
test('independent closed interval intersections for all 19,800 cross-history method pairs',async()=>{
  const s=await ready,orders=s.slots.slice(243,343);
  const points=orders.map(r=>['final','staged'].map(m=>Array.from(Buffer.from(r.value.first.slice(1)+r.value[m].slice(1),'hex'))));
  let comparisons=0,min=255,overlap=false;
  function touches(x,y,k){return x.every((v,c)=>Math.max(v-k,y[c]-k,0)<=Math.min(v+k,y[c]+k,255));}
  for(let i=0;i<100;i++)for(let j=0;j<i;j++)for(const x of points[i])for(const y of points[j]){
    assert.equal(touches(x,y,4),false);
    if(touches(x,y,5))overlap=true;
    min=Math.min(min,Math.max(...x.map((v,k)=>Math.abs(v-y[k]))));comparisons++;
  }
  assert.equal(comparisons,19800);assert.equal(min,9);assert.ok(overlap);
  for(const mode of ['unknown','final','staged']){
    const r=s.slots[376].value[mode];
    assert.deepEqual([r.endOnly,r.both,r.distance,r.guaranteed,r.overlap],[4,100,9,4,5]);
    assert.deepEqual(f.lookup(s,{mode,...r.midpoint,tolerance:5}).matches.map(m=>m.address),r.pair);
  }
});
test('equal shares yield three paths, six orders and one timestamped result',async()=>{
  const s=await ready,observation={last:'#C2B5BD',mode:'final'};
  const end=f.lookup(s,observation);assert.equal(end.paths.length,3);assert.equal(end.matches.length,6);
  assert.deepEqual(f.lookup(s,{...observation,first:'#DFAE9C'}).matches.map(m=>m.address),['0x124']);
  assert.equal(f.lookup(s,{...observation,first:'#000000'}).status,'NONE');
});
test('error handling and propagation of earlier holds',async()=>{
  const s=await ready;
  for(const q of [{first:'bad'},{last:'white'},{mode:'bad'},{tolerance:-1},{tolerance:.1},{tolerance:256}])
    assert.throws(()=>f.lookup(s,{last:'#C2B5BD',...q}),RangeError);
  const missing=await f.run(5,'+',8,[]);
  assert.equal(missing.status,'HOLD');assert.deepEqual(missing.slots,[]);
  assert.throws(()=>f.lookup(missing,{last:'#C2B5BD'}),RangeError);
  const zero=await f.run(5,'/',0);assert.equal(zero.status,'HOLD');
  assert.deepEqual(zero.slots.slice(233),s.slots.slice(233));
  const damaged=await old.run(1,'|',1);damaged.slots[199].value.pop();
  assert.throws(()=>f.extend(damaged),RangeError);
});
