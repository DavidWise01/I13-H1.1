'use strict';
const test=require('node:test'), assert=require('node:assert/strict');
const m=require('../docs/fibonacci-13.js'), f=require('../docs/fibonacci-21.js');
test('8 origin positions + 5 operants + 8 operators',async()=>{
  const state=await f.frame(5,8), slots=f.view(state,'+');
  assert.equal(slots.length,21);
  assert.deepEqual(slots.map(s=>Number(s.address)),Array.from({length:21},(_,i)=>i));
  assert.deepEqual(slots.slice(0,8).map(s=>s.value),[1,1,m.seed(),m.seed(),...state.genesis.leaves,f.root]);
  assert.deepEqual(slots.slice(8,13).map(s=>s.value),[-3,13,40,0.625,88]);
  assert.deepEqual(slots.slice(13).map(s=>s.value),[13,-13,13,-13,13,-13,13,-13]);
  assert.equal(state.rows[4].byte,'0x58');
  assert.deepEqual(f.view(state,'-').slice(13).map(s=>s.value),[-3,3,-3,3,-3,3,-3,3]);
  assert.throws(()=>f.view(state,'^'),RangeError);
});
test('a missing, repeated or conflicting witness blocks all arithmetic',async()=>{
  for(const reports of [[],[m.witness('A'),m.witness('A')],[m.witness('A'),{id:'B',pair:[['0x00',1],['0x01',0]]}]]){
    const s=await f.frame(1,1,reports);
    assert.equal(s.root,null);assert.deepEqual(s.rows,[]);assert.equal(f.view(s,'|'),null);
  }
  const ok=await f.frame(1,1,['B','A'].map(m.witness));
  assert.equal(ok.root,f.root);assert.equal(ok.rows[4].byte,'0x11');
});
test('all nibble pairs, all paths, no light/shadow cancellation of identity',async()=>{
  let ready=0,held=0;
  for(let x=0;x<16;x++) for(let y=0;y<16;y++) {
    const s=await f.frame(x,y);
    assert.equal(s.root,f.root);
    for(const [k,op] of m.operants.entries()) {
      const v=f.view(s,op), raw=[x-y,x+y,x*y,y?x/y:null,(x<<4)|y][k];
      assert.equal(v[k+8].value,raw);
      for(let j=0;j<4;j++){
        const [a,b]=v.slice(13+2*j,15+2*j);
        assert.equal(a.label,m.names[j]+' Light');assert.equal(b.label,m.names[j]+' Shadow');
        assert.equal(a.value,raw);assert.equal(b.value,raw===null?null:raw===0?0:-raw);
        if(raw===null)held+=2;else ready+=2;
      }
    }
  }
  assert.deepEqual([ready,held],[10112,128]);
});
