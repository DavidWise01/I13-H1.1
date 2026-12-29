'use strict';
const test=require('node:test'),assert=require('node:assert/strict');
const f=require('../docs/fibonacci-21.js'),m=require('../docs/fibonacci-34.js');
const {operants}=require('../docs/fibonacci-13.js');
test('21 intact positions plus 13 readings with addresses and source links',async()=>{
  const frame=await f.frame(5,8), s=m.read(frame,'+');
  assert.deepEqual(s.slots.slice(0,21),f.view(frame,'+'));
  assert.equal(s.root,f.root);
  assert.deepEqual(s.slots.map(t=>Number(t.address)),Array.from({length:34},(_,i)=>i));
  for(const [i,t] of s.slots.slice(21).entries()){
    assert.equal(t.source,s.slots[i+8].address);
    assert.equal(t.value,s.slots[i+8].value);
  }
  assert.deepEqual(JSON.parse(JSON.stringify(s)),s);
  const rel=m.analogy(s,0,1,4);
  assert.deepEqual(rel.offset,[0,0,0,0,1]);
  assert.deepEqual(rel.terms.map(t=>t.label),['Jane Light','Jane Shadow','Patricia Light','Patricia Shadow']);
  assert.equal(rel.terms[3].value,-13);
  assert.equal(rel.terms[3].effect.foreground,'Shadow');
});
test('all 512 ordered triples match exactly or return unmapped',()=>{
  let total=0,matched=0;
  for(let a=0;a<8;a++)for(let b=0;b<8;b++)for(let c=0;c<8;c++){
    const r=m.transfer(a,b,c);
    // Independent rule: a changed coordinate must start at the source.
    const [i,j,k]=[a,b,c].map(t=>Math.floor(t/2));
    const [p,q,t]=[a,b,c].map(t=>t%2);
    const expected=(i!==j&&i!==k)||(p!==q&&p!==t)?null:2*(i===j?k:j)+(p===q?t:q);
    assert.equal(r.d,expected);total++;
    if(r.d!==null){
      assert.equal(m.transfer(b,a,r.d).d,c);
      assert.deepEqual(m.vector(r.d),r.target);matched++;
    }
  }
  assert.deepEqual([total,matched],[512,168]);
  for(const n of [-1,8,0.5,'0'])assert.throws(()=>m.vector(n),RangeError);
});
test('order, connection, memory and foreground remain separate',async()=>{
  const l=(await m.run(5,'+',8)).slots.slice(26),r=(await m.run(8,'+',5)).slots.slice(26);
  assert.deepEqual(l.map(t=>t.value),r.map(t=>t.value));
  assert.equal(l[0].effect.from,l[1].effect.to);
  assert.equal(l[2].effect.retained.byte,'0x58');assert.equal(r[2].effect.retained.byte,'0x85');
  assert.equal(l[3].effect.retained,null);assert.equal(l[4].effect.foreground,l[5].effect.background);
  assert.deepEqual(l[6].effect,{order:'0x58',delta:-3});assert.deepEqual(l[7].effect,r[6].effect);
  const z=m.analogy(await m.run(1,'-',1),0,1,4);
  assert.equal(z.terms[2].value,0);assert.equal(z.terms[3].value,0);
  assert.notDeepEqual(z.terms[2].vector,z.terms[3].vector);
});
test('all 256 input pairs across five operants and eight readings',async()=>{
  let ok=0,hold=0;
  for(let x=0;x<16;x++)for(let y=0;y<16;y++){
    const frame=await f.frame(x,y);
    for(const [i,op] of operants.entries()){
      const state=m.read(frame,op),raw=[x-y,x+y,x*y,y?x/y:null,x*16+y][i];
      assert.equal(state.status,raw===null?'HOLD':'READY');
      for(const [j,s] of state.slots.slice(26).entries()){
        assert.equal(s.input,state.slots[21+i].address);
        assert.equal(s.value,raw===null?null:raw===0?0:j%2?-raw:raw);
        if(raw===null){assert.equal(s.effect,null);hold++;}else{assert.ok(s.effect);ok++;}
      }
    }
  }
  assert.deepEqual([ok,hold],[10112,128]);
});
test('failed genesis supplies no slots or analogy',async()=>{
  const s=await m.run(5,'+',8,[]);
  assert.equal(s.status,'HOLD');assert.deepEqual(s.slots,[]);
  assert.equal(m.analogy(s,0,1,4).status,'HOLD');
});
