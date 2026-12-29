'use strict';
const test=require('node:test'),assert=require('node:assert/strict');
const prev=require('../docs/fibonacci-4181.js'),f=require('../docs/fibonacci-6765.js');
const ready=f.run(5,'+',8);
const ids=[0,1,2,3,4,5,6,7];
const V=ids.map(i=>[0,1,2,3].map(j=>Number((i>>1)===j)).concat(i%2));
const key=v=>v.join();
const move=(v,a,b)=>v.map((x,j)=>x-V[a][j]+V[b][j]);
const toId=v=>V.findIndex(w=>key(w)===key(v));
test('4181 unchanged, all 2584 new positions addressed, JSON round trip',async()=>{
  const s=await ready;
  assert.deepEqual(s.slots.slice(0,4181),(await prev.run(5,'+',8)).slots);
  assert.deepEqual(s.slots.map(r=>Number(r.address)),Array.from({length:6765},(_,i)=>i));
  assert.deepEqual(JSON.parse(JSON.stringify(s)),s);
});
test('all 344 strict failures retain vectors, source and exact reverse',async()=>{
  const {slots}=await ready,events=slots.slice(4181,4525);
  const missing=slots.slice(2584,3096).filter(r=>r.value.d===null);
  assert.deepEqual(events.map(e=>e.value.source),missing.map(t=>t.address));
  for(const {address,value:t} of events){
    const row=slots[Number(t.state)].value;
    assert.ok(row.events.includes(address));
    assert.deepEqual(row.vector,move(V[t.x],t.a,t.b));
    assert.deepEqual(t.vector,row.vector);
    assert.deepEqual(t.inverse,[t.b,t.a]);
    assert.equal(toId(move(t.vector,...t.inverse)),t.x);
    assert.ok(row.choices.some(r=>r.a===t.b&&r.b===t.a&&r.to===t.x));
  }
});
test('all 64 labeled moves per vector and their distinct endpoints',async()=>{
  const {slots}=await ready,dist={},families={};
  const states=slots.slice(4525,4629);
  assert.equal(new Set(states.map(x=>key(x.value.vector))).size,104);
  for(const {value:v} of states){
    const expected=[];
    for(const a of ids)for(const b of ids){
      const to=toId(move(v.vector,a,b));if(to!==-1)expected.push({a,b,to});
    }
    assert.deepEqual(expected,v.choices);
    assert.deepEqual([...new Set(expected.map(t=>t.to))].sort(),v.distinct);
    const history=new Set(v.events.map(e=>slots[Number(e)].value.x));
    assert.deepEqual(history,new Set(v.distinct));
    dist[history.size]=(dist[history.size]||0)+1;
    families[v.family]=(families[v.family]||0)+1;
  }
  assert.deepEqual(dist,{1:24,2:48,4:32});
  assert.deepEqual(families,{identity:48,polarity:8,both:48});
});
test('all 4096 routes, 584 recoveries and unchanged endpoints',async()=>{
  const {slots}=await ready,results={complete:0,recovered:0,unmapped:0};
  const records=slots.slice(5069,5653);
  const linked=new Set(records.map(r=>[r.value.route,r.value.x].join()));
  assert.equal(linked.size,584);
  for(const a of ids)for(const b of ids)for(const c of ids)for(const x of ids){
    const r=f.replay(a,b,c,x),v=move(V[x],a,b),target=move(v,b,c);
    assert.deepEqual(r.middle,v);assert.deepEqual(r.end,target);
    assert.deepEqual(target,move(V[x],a,c));
    const status=toId(target)<0?'unmapped':toId(v)<0?'recovered':'complete';
    assert.equal(r.status,status);
    assert.equal(linked.has([slots[3096+64*a+8*b+c].address,x].join()),status==='recovered');
    results[status]++;
  }
  assert.deepEqual(results,{complete:760,recovered:584,unmapped:2752});
  for(const r of records){
    const t=slots[Number(r.value.event)].value;
    assert.ok(t.recoveries.includes(r.address));
    assert.equal(toId(move(t.vector,t.b,r.value.c)),r.value.result);
  }
});
test('independent breadth-first enumeration confirms distance and 552 shortest paths',async()=>{
  const {slots}=await ready,seen=new Map(V.map(v=>[key(v),0]));
  let frontier=V;
  for(const [i,n] of [104,440,1176].entries()){
    const next=[];
    for(const v of frontier)for(const a of ids)for(const b of ids){
      const t=move(v,a,b);
      if(!seen.has(key(t))){next.push(t);seen.set(key(t),i+1);assert.equal(f.depth(t),i+1);}
    }
    assert.equal(next.length,n);frontier=next;
  }
  const vec=addr=>{const o=slots[Number(addr)];return o.vector||o.value.vector;};
  const paths=slots.slice(6205,6757);
  assert.equal(new Set(paths.map(p=>key(vec(p.value.state)))).size,552);
  for(const {value:{state,path}} of paths){
    let v=vec(state);
    assert.equal(seen.get(key(v)),path.length);
    for(const step of path){v=move(v,...step.move);assert.deepEqual(vec(step.to),v);}
    assert.ok(toId(v)>=0);
  }
  for(const {value:t} of slots.slice(5653,6205)){
    const neighbors=new Set(),counts=[0,0,0,0];
    for(const a of ids)for(const b of ids)neighbors.add(key(move(vec(t.state),a,b)));
    assert.equal(neighbors.size,39);
    for(const v of neighbors)counts[seen.get(v)]++;
    assert.deepEqual(t.counts,counts);
  }
});
test('unbounded family, impossible inputs, upstream HOLD and altered history',async()=>{
  let v=V[0];
  for(let i=0;i<=256;i++){
    assert.deepEqual(v,[1-i,i,0,0,0]);assert.equal(f.depth(v),Math.max(0,i-1));
    v=f.translate(v,0,2);
  }
  for(const bad of [[0,0,0,0,0],[0,0,0,1,.5],[0,1,0],[],null])assert.throws(()=>f.depth(bad),RangeError);
  assert.throws(()=>f.translate(V[1],8,0),RangeError);
  const h=await f.run(5,'+',8,[]);assert.equal(h.status,'HOLD');assert.deepEqual(h.slots,[]);
  const s=structuredClone(await ready);s.slots.length=4181;s.slots[2584].value.target[0]=9;
  assert.throws(()=>f.extend(s),RangeError);
});
