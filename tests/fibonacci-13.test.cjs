// Run with Node 22+ using node --test tests/fibonacci-13.test.cjs
const test=require('node:test');
const assert=require('node:assert/strict');
const m=require('../docs/fibonacci-13.js');
const reports=()=>['A','B'].map(m.witness);
test('Fibonacci counts, labels and ordered genesis',async()=>{
  const fib=m.seed().map(p=>p[1]);
  while(fib.length<7)fib.push(fib.at(-2)+fib.at(-1));
  assert.deepEqual(fib,[1,1,2,3,5,8,13]);
  const stamp=await m.lock(m.seed(),reports());
  assert.deepEqual([reports().length,stamp.leaves.length,m.operants.length,m.operators.length,m.operants.length+m.operators.length],fib.slice(2));
  assert.deepEqual(m.operants,['-','+','*','/','|']);
  assert.deepEqual(m.names,['Jane','Icarium','Patricia','TOPH']);
  assert.equal(stamp.root,'73b4b427308270c76121c5ba28e59e920e15f6385fb00dc0e2da2fc68c5e37a2');
  assert.deepEqual(await m.lock(m.seed(),reports().reverse()),stamp);
});
test('invalid seed or either report blocks execution',async()=>{
  const changed=reports(); changed[1].pair[1][1]=0;
  const badA=reports(); badA[0].pair.reverse();
  for(const [seed,w] of [[m.seed(),[]],[m.seed(),[m.witness('A')]],
    [m.seed(),[m.witness('A'),m.witness('A')]],[m.seed(),changed],[m.seed(),badA],
    [m.seed().reverse(),reports()],[m.seed(),[...reports(),m.witness('C')]]]){
    const r=await m.run(seed,w,1,'|',1,0);
    assert.equal(r.genesis.root,null);assert.equal(r.result,null);
  }
});
test('256 pairs × five operants × eight signed operators',async()=>{
  const bytes=new Set();
  let ready=0,held=0;
  for(let x=0;x<16;x++)for(let y=0;y<16;y++)for(let i=0;i<8;i++){
    for(const op of m.operants){
      const {result:r}=await m.run(m.seed(),reports(),x,op,y,i);
      if(op==='/'&&y===0){assert.equal(r.status,'HOLD');held++;continue}
      const raw={'-':x-y,'+':x+y,'*':x*y,'/':x/y,'|':(x<<4)|y}[op];
      assert.equal(r.raw,raw);assert.equal(r.value,raw===0?0:i%2?-raw:raw);
      assert.equal(r.operator.name,m.names[i>>1]);assert.equal(r.operator.sign,i%2?-1:1);
      if(op==='|'){assert.equal(Number(r.byte),raw);assert.equal(r.byte.length,4);bytes.add(r.byte)}
      ready++;
    }
  }
  assert.equal(bytes.size,256);assert.equal(ready,10112);assert.equal(held,128);
});
test('invalid inputs never produce a result',async()=>{
  for(const v of [-1,16,0.5,NaN,'1',null])await assert.rejects(m.run(m.seed(),reports(),v,'|',1,0),RangeError);
  await assert.rejects(m.run(m.seed(),reports(),1,'?',1,0),RangeError);
  await assert.rejects(m.run(m.seed(),reports(),1,'+',1,8),RangeError);
});
