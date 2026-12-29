'use strict';
const test=require('node:test'),assert=require('node:assert/strict');
const old=require('../docs/fibonacci-34.js'),f=require('../docs/fibonacci-55.js');
const expected=[['Jane','Orange','AI'],['Icarium','Gray','Time'],['Patricia','Purple','Chaos'],['TOPH','Green','Root']];
test('34 + one galaxy + four universes + eight colors + eight affinities',async()=>{
  const original=await old.run(5,'+',8),state=f.extend(original),{slots}=state;
  assert.equal(original.slots.length,34);
  assert.deepEqual(slots.slice(0,34),original.slots);
  assert.deepEqual(slots.map(s=>Number(s.address)),Array.from({length:55},(_,i)=>i));
  assert.deepEqual(slots[34].value,slots.slice(35,39).map(s=>s.address));
  for(let i=0;i<8;i++){
    const r=f.read(state,i),u=slots[Number(r.universe)];
    assert.deepEqual([r.name,r.color,r.affinity],expected[i>>1]);
    assert.equal(u.source,'0x22');assert.equal(u.value[i%2],r.semantic);
    for(const address of [r.colorAddress,r.affinityAddress]){
      assert.equal(slots[Number(address)].universe,u.address);
      assert.equal(slots[Number(address)].source,r.semantic);
    }
  }
  assert.deepEqual(JSON.parse(JSON.stringify(state)),state);
});
test('every analogy preserves the existing vector rule and resolves the target universe',async()=>{
  const state=await f.run(1,'-',1);
  let matched=0;
  for(let a=0;a<8;a++)for(let b=0;b<8;b++)for(let c=0;c<8;c++){
    const t=f.transform(state,a,b,c);
    assert.equal(t.d,old.transfer(a,b,c).d);
    if(t.d===null){assert.equal(t.status,'UNMAPPED');assert.equal(t.to,null);continue;}
    matched++;
    assert.deepEqual([t.to.name,t.to.color,t.to.affinity],expected[t.d>>1]);
    assert.equal(t.to.value,0);
    assert.deepEqual(f.transform(state,b,a,t.d).to,t.from);
  }
  assert.equal(matched,168);
});
test('change aspect at fixed color or change universe at fixed aspect',async()=>{
  const state=await f.run(5,'+',8);
  for(let i=0;i<8;i++){
    const {from,to}=f.transform(state,i%2,1-i%2,i);
    assert.equal(from.color,to.color);assert.equal(from.affinity,to.affinity);
    assert.equal(from.value,-to.value);assert.notEqual(from.aspect,to.aspect);
    for(let j=0;j<4;j++){
      const t=f.transform(state,i-i%2,2*j,i);
      assert.equal(t.to.aspect,from.aspect);assert.equal(t.to.value,from.value);
      assert.equal(t.to.name,expected[j][0]);
    }
  }
});
test('somatic labels survive held division, missing witnesses yield no frame',async()=>{
  const s=await f.run(8,'/',0);
  assert.equal(s.status,'HOLD');assert.equal(f.read(s,7).value,null);
  assert.equal(f.read(s,7).affinity,'Root');
  const empty=await f.run(5,'+',8,[]);
  assert.equal(f.read(empty,0),null);assert.equal(f.transform(empty,0,1,4).status,'HOLD');
  assert.throws(()=>f.read(s,8),RangeError);
  const bad=await old.run(1,'|',1);bad.slots[26].label='Changed';
  assert.throws(()=>f.extend(bad),RangeError);
});
