'use strict';
const test=require('node:test'),assert=require('node:assert/strict');
const f=require('../docs/fibonacci-4181.js'),prev=require('../docs/fibonacci-2584.js');
const ready=f.run(5,'+',8);
const ids=Array.from({length:8},(_,i)=>i);
// Reference rule independent of one-hot vector addition.
function apply(a,b,x){
  const name=a>>1,target=b>>1,origin=x>>1;
  if(name!==target&&name!==origin)return null;
  if(a%2!==b%2&&a%2!==x%2)return null;
  return 2*(name===target?origin:target)+(a%2===b%2?x%2:b%2);
}
test('2584 unchanged, 1597 new positions, JSON survives a round trip',async()=>{
  const s=await ready;
  assert.deepEqual(s.slots.slice(0,2584),(await prev.run(5,'+',8)).slots);
  assert.deepEqual(s.slots.map(v=>Number(v.address)),Array.from({length:4181},(_,i)=>i));
  const copy=JSON.parse(JSON.stringify(s));assert.deepEqual(copy,s);
  assert.deepEqual(f.lookup(copy,0,2,1,6),f.lookup(s,0,2,1,6));
});
test('direct outcome classes and all inverse transfers',async()=>{
  const s=await ready,counts={};
  for(const a of ids)for(const c of ids)for(const x of ids){
    const t=f.direct(a,c,x),d=apply(a,c,x);
    assert.equal(t.d,d);
    assert.deepEqual(s.slots[2584+64*a+8*c+x].value,t);
    const key=d===null?'unmapped':x===d?'same':(x>>1)===(d>>1)?'polarity':x%2===d%2?'identity':'both';
    assert.equal(t.change,key);
    counts[key]=(counts[key]||0)+1;
    if(d!==null)assert.equal(f.direct(c,a,d).d,x);
  }
  assert.deepEqual(counts,{same:64,identity:48,polarity:32,both:24,unmapped:344});
  assert.deepEqual(counts,s.slots[4180].value.direct);
});
test('all signed sequences used once, including unmapped intermediate vectors',async()=>{
  const s=await ready,seen=new Set(),counts={complete:0,directOnly:0,unmapped:0};
  for(const a of ids)for(const b of ids)for(const c of ids)for(const x of ids){
    const y=apply(a,b,x),d=y===null?null:apply(b,c,y),end=apply(a,c,x);
    const t=f.lookup(s,a,b,c,x);
    const status=d!==null?'complete':end!==null?'directOnly':'unmapped';
    assert.equal(t.status,status);counts[status]++;
    assert.equal(t.shortcut.d,end);
    assert.equal(t.first.d,y);assert.equal(t.result,d);
    assert.equal(t.blockedAt,y===null?1:d===null?2:null);
    assert.equal(t.via.includes(b),d!==null);
    if(d!==null){
      assert.equal(d,end);
      assert.equal(f.route(c,b,a,d).result,x);
    }
    if(status==='directOnly')assert.equal(t.blockedAt,1);
    const src=t.source;
    assert.equal(src.first,y);assert.equal(src.result,d);assert.equal(src.status,status);
    assert.deepEqual(s.slots[Number(src.sequence)].value[src.pattern],[a,b,c,x].map(i=>s.slots[26+i].address));
    seen.add([src.sequence,src.pattern].join());
  }
  assert.equal(seen.size,4096);
  assert.deepEqual(counts,{complete:760,directOnly:584,unmapped:2752});
  assert.deepEqual(s.slots[4180].value.routes,counts);
  assert.deepEqual(s.slots[4179].value.histogram,{0:344,1:24,2:48,4:32,8:64});
});
test('all 39 offsets, 16 name pairs and four polarity pairs reconcile',async()=>{
  const s=await ready,offsets=s.slots.slice(4120,4159).map(x=>x.value);
  assert.equal(new Set(offsets.map(r=>r.offset.join())).size,39);
  assert.equal(new Set(offsets.flatMap(r=>r.relations.map(p=>p.join()))).size,64);
  for(const r of offsets)for(const [a,c] of r.relations)assert.deepEqual(r.map,ids.map(x=>apply(a,c,x)));
  for(const rows of [s.slots.slice(4159,4175),s.slots.slice(4175,4179)]){
    for(const [key,n] of Object.entries(s.slots[4180].value.direct))
      assert.equal(rows.reduce((sum,t)=>sum+t.value.counts[key],0),n);
  }
});
test('changing just the middle operator changes feasibility',()=>{
  assert.equal(f.route(0,2,1,6).status,'directOnly');
  assert.equal(f.route(0,2,1,6).shortcut.d,7);
  assert.equal(f.route(0,2,6,1).result,7);
  assert.equal(f.route(0,3,6,1).status,'directOnly');
  assert.equal(f.route(0,2,7,4).status,'unmapped');
  assert.equal(f.route(0,2,7,0).result,7);
});
test('HOLD and invalid or altered records',async()=>{
  const h=await f.run(5,'+',8,[]);assert.equal(h.status,'HOLD');assert.deepEqual(h.slots,[]);
  assert.equal(f.lookup(h,0,1,2,3).status,'HOLD');
  for(const bad of [null,8,-1,'1',1.5])assert.throws(()=>f.route(0,bad,2,3),RangeError);
  const s=await ready,b=structuredClone(s);b.slots.length=2584;
  b.slots[1629].value[0][0]='0x1B';assert.throws(()=>f.extend(b),RangeError);
  const zero=structuredClone(s);zero.slots.length=2584;zero.slots[26].vector[0]=0;
  assert.throws(()=>f.extend(zero),RangeError);
});
