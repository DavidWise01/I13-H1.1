'use strict';
const test=require('node:test'),assert=require('node:assert/strict');
const prior=require('../docs/fibonacci-55.js'),m=require('../docs/fibonacci-89.js');
test('55 intact + 28 distinct pairs + six equal-light blends',async()=>{
  const original=await prior.run(5,'+',8),s=m.extend(original);
  assert.equal(original.slots.length,55);
  assert.deepEqual(s.slots.slice(0,55),original.slots);
  assert.deepEqual(s.slots.map(p=>Number(p.address)),Array.from({length:89},(_,i)=>i));
  const pairs=s.slots.slice(55,83),palette=s.slots.slice(83);
  assert.equal(new Set(pairs.map(p=>p.indices.join(','))).size,28);
  assert.equal(pairs.filter(p=>p.blend===null).length,4);
  for(const p of palette)assert.equal(pairs.filter(t=>t.blend===p.address).length,4);
  assert.deepEqual(palette.map(p=>p.value),['#DFAE9C','#E195C1','#CAC080','#BAABE7','#9BD0B8','#9EBDD7']);
  assert.deepEqual(JSON.parse(JSON.stringify(s)),s);
});
test('linear-light midpoint and exact same-color recovery',()=>{
  assert.equal(m.mix('#000000','#FFFFFF'),'#BCBCBC');
  for(let v=0;v<256;v++){
    const c='#'+v.toString(16).toUpperCase().padStart(2,'0').repeat(3);
    assert.equal(m.mix(c,c),c);
  }
  assert.throws(()=>m.mix('#FF','#00'),RangeError);
});
test('all 56 directed choices at positive, negative, zero, packed and held values',async()=>{
  for(const [x,op,y] of [[5,'+',8],[5,'-',8],[1,'-',1],[1,'|',1],[5,'/',0]]){
    const s=await m.run(x,op,y);
    let attract=0,repel=0;
    for(let i=0;i<8;i++)for(let j=0;j<8;j++){
      if(i===j){assert.throws(()=>m.select(s,i,j),RangeError);continue;}
      const t=m.select(s,i,j),u=m.select(s,j,i);
      assert.deepEqual(t.pair,u.pair);assert.deepEqual(t.a,u.b);
      assert.deepEqual(t.signs,[(i%2?-1:1),(j%2?-1:1)]);
      assert.equal(t.electric,i%2===j%2?'Repel':'Attract');
      assert.equal(t.pair.rgb,m.mix(t.a.rgb,t.b.rgb));
      assert.equal(t.status,op==='/'?'HOLD':'READY');
      if(t.electric==='Attract')attract++;else repel++;
    }
    assert.deepEqual([attract,repel],[32,24]);
    assert.equal(m.select(s,0,7).pair.rgb,m.select(s,0,6).pair.rgb);
  }
});
test('both real generators preserve norm and orientation and invert exactly',()=>{
  const E=[[1,0,0],[0,1,0],[0,0,1]];
  const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
  for(const plane of ['12','23'])for(const sign of [1,-1]){
    const columns=E.map(v=>m.turn(plane,sign,v));
    for(let i=0;i<3;i++){
      for(let j=0;j<3;j++)assert.equal(dot(columns[i],columns[j]),Number(i===j));
      assert.deepEqual(m.turn(plane,-sign,columns[i]),E[i]);
    }
    const [[a,b,c],[d,e,f],[g,h,i]]=columns;
    assert.equal(a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g),1);
  }
});
test('for all four signs and three basis choices the two orders disagree',()=>{
  for(const a of [-1,1])for(const b of [-1,1])for(let k=1;k<=3;k++){
    const p=m.order(a,b,k);
    assert.notDeepEqual(p.AB[1],p.BA[1]);
    if(k===1){assert.deepEqual(p.AB[1],[0,0,a*b]);assert.deepEqual(p.BA[1],[0,a,0]);}
    for(const v of [...p.AB,...p.BA])assert.equal(v.reduce((s,n)=>s+n*n,0),1);
  }
  assert.throws(()=>m.order(1,0),RangeError);assert.throws(()=>m.order(1,1,4),RangeError);
});
test('no genesis means no pair data',async()=>{
  const s=await m.run(5,'+',8,[]);
  assert.deepEqual(s.slots,[]);assert.equal(m.select(s,0,1).status,'HOLD');
});
