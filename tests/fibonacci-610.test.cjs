'use strict';
const test=require('node:test'),assert=require('node:assert/strict');
const prev=require('../docs/fibonacci-377.js'),f=require('../docs/fibonacci-610.js');
const ready=f.run(5,'+',8);
test('377 intact + 32 ordered branches + 100 trees + 100 order counts + one summary',async()=>{
  const s=await ready;
  assert.deepEqual(s.slots.slice(0,377),(await prev.run(5,'+',8)).slots);
  assert.deepEqual(s.slots.map(r=>Number(r.address)),Array.from({length:610},(_,i)=>i));
  assert.deepEqual(JSON.parse(JSON.stringify(s)),s);
  for(const trial of s.slots.slice(509,609)){
    const tree=s.slots[Number(trial.source)];
    const a=f.trace(s,tree.source);
    assert.equal(a.length,4);
    assert.deepEqual(f.roots(s).map(u=>a.filter(k=>u.address===k).length),tree.value.shares);
    assert.equal(trial.value.parents,(a[0]===a[1]?1:2)*(a[2]===a[3]?1:2));
  }
  assert.deepEqual([1,2,4].map(n=>s.slots.slice(509,609).filter(t=>t.value.parents===n).length),[16,48,36]);
});
test('all 4^4 ordered origin lists occur once and reproduce their branch colors',async()=>{
  const s=await ready,base=f.roots(s),all=f.expand(s),seen=new Set();
  for(const r of all){
    seen.add(r.leaves.join());
    const [x,y,z,w]=r.leaves.map(a=>base.find(u=>u.address===a));
    assert.equal(x.rgb,r.aFirst);assert.equal(z.rgb,r.bFirst);
    assert.equal(s.slots[Number(r.branches[0])].value.mix,r.aMix);
    assert.deepEqual(r.leaves.slice().sort(),f.trace(s,r.history).sort());
    assert.deepEqual(r.leaves,[x.address,y.address,z.address,w.address]);
  }
  assert.equal(seen.size,256);
  for(const a of base)for(const b of base)for(const c of base)for(const d of base)
    assert.ok(seen.has([a,b,c,d].map(u=>u.address).join()));
});
test('every exact observation subset recovers its source and reproduces the census',async()=>{
  const s=await ready,all=f.expand(s);
  for(const mode of ['final','staged','unknown']){
    const stats=s.slots[609].value[mode];
    assert.deepEqual(stats.map(t=>t.unique),mode==='staged'?[4,16,26,64,26,64,104,256]:[4,16,16,64,16,64,64,256]);
    for(const {mask,unique,worst} of stats){
      const sizes=all.map(r=>Math.max(...(mode==='unknown'?['final','staged']:[mode]).map(m=>{
        const answer=f.lookup(s,{...f.observe(r,mask,m),mode});
        assert.ok(answer.matches.some(v=>v.leaves.join()===r.leaves.join()));
        return answer.matches.length;
      })));
      assert.equal(Math.max(...sizes),worst);
      assert.equal(sizes.filter(n=>n===1).length,unique);
    }
  }
});
test('equal shares narrow from 24 candidates to 4, 2, then 1',async()=>{
  const s=await ready,r=f.expand(s).find(t=>t.history==='0x124');
  assert.deepEqual([0,1,3,7].map(k=>f.lookup(s,f.observe(r,k)).matches.length),[24,4,2,1]);
  assert.deepEqual(f.lookup(s,f.observe(r,7)).matches[0].leaves,['0x23','0x24','0x25','0x26']);
});
test('four observations separate all histories at ±5, and the first overlap occurs at ±6',async()=>{
  const s=await ready,all=f.expand(s);
  const points=all.map(r=>['final','staged'].map(m=>Buffer.from([r.aFirst,r.aMix,r.bFirst,r[m]].map(c=>c.slice(1)).join(''),'hex')));
  let pairs=0,best=255;
  for(let i=0;i<256;i++)for(let j=0;j<i;j++)for(const p of points[i])for(const q of points[j]){
    let d=0;for(let k=0;k<12;k++)d=Math.max(d,Math.abs(p[k]-q[k]));
    assert.ok(d>10);pairs++;best=Math.min(best,d);
  }
  assert.equal(pairs,130560);assert.equal(best,11);
  const query={aFirst:'#FF994C',aMix:'#FF994C',bFirst:'#BC91FF',last:'#DBA7AA'};
  assert.equal(f.lookup(s,{...query,tolerance:5}).matches.length,1);
  assert.deepEqual(f.lookup(s,{...query,tolerance:6}).matches.map(t=>t.history),['0xFA','0xFC']);
});
test('holds, impossible observations and inconsistent source records',async()=>{
  const s=await ready;
  assert.equal(f.lookup(s,{last:'#000000'}).status,'NONE');
  assert.throws(()=>f.lookup(s,{last:'not RGB'}),RangeError);
  const missing=await f.run(5,'+',8,[]);assert.equal(missing.status,'HOLD');assert.deepEqual(missing.slots,[]);
  const zero=await f.run(5,'/',0);assert.equal(zero.status,'HOLD');
  assert.deepEqual(zero.slots.slice(377),s.slots.slice(377));
  const bad=structuredClone(s);bad.slots.length=377;bad.slots[237].source='0xED';
  assert.throws(()=>f.extend(bad),RangeError);
});
