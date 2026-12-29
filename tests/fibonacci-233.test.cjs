'use strict';
const test=require('node:test'),assert=require('node:assert/strict');
const prev=require('../docs/fibonacci-144.js'),m=require('../docs/fibonacci-233.js');
const run=m.run(5,'+',8);
test('144 original + 55 histories + 33 ambiguous colors by method + one summary',async()=>{
  const s=await run,base=await prev.run(5,'+',8);
  assert.deepEqual(s.slots.slice(0,144),base.slots);
  assert.deepEqual(s.slots.map(r=>Number(r.address)),Array.from({length:233},(_,i)=>i));
  const groups=s.slots.slice(199,232);
  for(const mode of ['final','staged']){
    const subset=groups.filter(g=>g.mode===mode);
    assert.equal(subset.length,mode==='final'?19:14);
    assert.equal(subset.filter(g=>g.value.length===3).length,1);
    for(const g of subset)assert.deepEqual(g.value,m.lookup(s,g.rgb,mode).matches.map(x=>x.address));
  }
  assert.deepEqual(s.slots[232].value,{
    final:{colors:35,unique:16,ambiguousColors:19,withinOne:16,shareMatches:55},
    staged:{colors:40,unique:26,ambiguousColors:14,withinOne:16,shareMatches:55}
  });
  assert.deepEqual(JSON.parse(JSON.stringify(s)),s);
});
test('all histories replay to their shares and all exact and near queries include the original',async()=>{
  const s=await run;
  for(const h of s.slots.slice(144,199)){
    const r=m.trace(s,h.source);
    assert.deepEqual(r.inputs.map(p=>p.address),h.parents);
    const leaves=r.inputs.flatMap(p=>p.parts);
    assert.deepEqual(r.shares,[0,1,2,3].map(i=>leaves.filter(n=>n===i).length));
    for(const mode of ['final','staged']){
      for(const tolerance of [0,1]){
        const entry=h.value[mode],lookup=m.lookup(s,r[mode],mode,tolerance);
        assert.equal(lookup.compositions,1);
        const ids=lookup.matches.map(x=>x.address);
        assert.ok(ids.includes(r.address));
        assert.deepEqual(ids,tolerance?entry.withinOne:entry.exact);
        const unknown=m.lookup(s,r[mode],'unknown',tolerance);
        assert.equal(unknown.compositions,1);
        assert.equal(new Set(unknown.matches.map(x=>x.address)).size,unknown.matches.length);
        assert.ok(unknown.matches.some(x=>x.address===r.address));
      }
    }
  }
});
test('known, unknown and near RGB measurements distinguish different histories',async()=>{
  const s=await run;
  const candidates=(...args)=>m.lookup(s,...args).matches.map(t=>t.address);
  assert.deepEqual(candidates('#cdacc6','final'),['0x67','0x7E']);
  assert.deepEqual(candidates('#CDACC6','staged'),['0x67']);
  assert.deepEqual(candidates('#CEADC6','staged'),['0x7E']);
  assert.deepEqual(candidates('#CEADC6','staged',1),['0x67','0x7E']);
  assert.deepEqual(candidates('#CDACC6','unknown'),['0x67','0x7E']);
  assert.deepEqual(candidates('#C2B5BD','final'),['0x80','0x84','0x87']);
  assert.equal(m.lookup(s,'#000000','unknown',1).status,'NONE');
  for(const args of [['#abc'],['#GGGGGG'],['#112233','bad'],['#112233','final',2]])
    assert.throws(()=>m.lookup(s,...args),RangeError);
  assert.throws(()=>m.trace(s,'0xFF'),RangeError);
});
test('exhaustive valid ±1 RGB observations preserve the shares of each path',async()=>{
  const s=await run;
  for(const mode of ['final','staged']){
    let stable=0,observations=0,unambiguous=0;
    for(const row of s.slots.slice(89,144)){
      const rgb=Buffer.from((mode==='final'?row.value:row.staged).slice(1),'hex');
      let alwaysUnique=true;
      for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++)for(let k=-1;k<=1;k++){
        const values=[i,j,k].map((d,n)=>d+rgb[n]);
        if(values.some(n=>n<0||n>255))continue;
        const r=m.lookup(s,'#'+Buffer.from(values).toString('hex'),mode,1);
        assert.ok(r.matches.some(x=>x.address===row.address));
        assert.equal(r.compositions,1);observations++;
        if(r.status==='UNIQUE')unambiguous++;else alwaysUnique=false;
      }
      if(alwaysUnique)stable++;
    }
    assert.deepEqual([stable,observations,unambiguous],[16,1467,mode==='final'?414:516]);
  }
});
test('reject changed path, no genesis and held division retain earlier behavior',async()=>{
  const prevState=await prev.run(1,'|',1);
  prevState.slots[90].source.reverse();
  assert.throws(()=>m.extend(prevState),RangeError);
  const empty=await m.run(5,'+',8,[]);
  assert.deepEqual(empty.slots,[]);assert.equal(empty.status,'HOLD');
  assert.throws(()=>m.lookup(empty,'#CDACC6'),RangeError);
  const held=await m.run(8,'/',0);
  assert.equal(held.status,'HOLD');assert.deepEqual(held.slots.slice(144),(await run).slots.slice(144));
});
