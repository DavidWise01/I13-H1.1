'use strict';
const test=require('node:test'),assert=require('node:assert/strict');
const f=require('../docs/fibonacci-1597.js'),prev=require('../docs/fibonacci-987.js');
const ready=f.run(5,'+',8);
test('987 positions preserved, 610 appended and serializable',async()=>{
  const s=await ready;
  assert.deepEqual(s.slots.slice(0,987),(await prev.run(5,'+',8)).slots);
  assert.deepEqual(s.slots.map(x=>Number(x.address)),Array.from({length:1597},(_,i)=>i));
  const copy=JSON.parse(JSON.stringify(s));assert.deepEqual(copy,s);
  assert.deepEqual(f.next(copy,{final:'#B9B0E1'}),f.next(s,{final:'#B9B0E1'}));
});
test('every rendering reaches its true order with no repeats or surplus questions',async()=>{
  const s=await ready,dist=[0,0,0,0,0],base={slots:s.slots.slice(0,987)};
  let bits=0;
  for(let i=0;i<256;i++)for(let r=0;r<27;r++)for(const m of ['final','staged']){
    const values=f.sample(s,i,r,m),v=prev.observe(base,i,r,4,'bit',m);
    assert.deepEqual(Object.values(values),v.readings.concat(v.info));
    const data={final:values.final};
    for(;;){
      const a=f.next(s,data);assert.ok(a.sequences.includes(i));
      if(a.status==='UNIQUE'){
        assert.deepEqual(a.sequences,[i]);assert.equal(a.ask,null);
        dist[Object.keys(data).length-1]++;break;
      }
      assert.ok(a.sequences.length>1);
      assert.ok(f.sensors.includes(a.ask)&&!(a.ask in data));
      assert.equal(a.ask,a.options.toSorted((x,y)=>x.cost-y.cost)[0].sensor);
      if(a.ask==='bit')bits++;
      data[a.ask]=values[a.ask];
    }
  }
  assert.deepEqual(dist,[216,738,9132,3738,0]);assert.equal(bits,84);
});
test('verify fixed orders independently from projected observation groups',async()=>{
  const s=await ready,rows=[];
  for(let i=0;i<256;i++)for(let r=0;r<27;r++)for(const method of ['final','staged'])
    rows.push([i,f.sample(s,i,r,method)]);
  const fixed=s.slots.slice(1526,1550);
  assert.equal(new Set(fixed.map(x=>x.order.join())).size,24);
  for(const {order,value} of fixed){
    assert.deepEqual(order.toSorted(),f.sensors.slice(1).sort());
    let open=rows,total=0,worst=0;
    const keys=[];
    for(const k of ['final',...order]){
      if(!open.length)break;
      keys.push(k);total+=open.length;worst++;
      const map=new Map(),key=v=>keys.map(q=>v[q]).join('/');
      for(const [i,v] of open){
        const id=key(v);
        if(!map.has(id))map.set(id,i);
        if(map.get(id)!==i)map.set(id,-1);
      }
      open=open.filter(([,v])=>map.get(key(v))===-1);
    }
    assert.equal(open.length,0);assert.deepEqual(value,{total,worst});assert.equal(worst,5);
  }
  assert.equal(Math.min(...fixed.map(x=>x.value.total)),47650);
});
test('sequence, recipe, visit and frequency records reconcile',async()=>{
  const s=await ready,stats=s.slots.at(-1).value;
  assert.deepEqual(stats.total,{jane:44040,fixed:47650,original:50937});
  assert.deepEqual(stats.comparisons,{fewer:4263,same:8260,more:1301});
  assert.deepEqual(stats.worst,{jane:4,fixed:5,original:5});
  for(const policy of Object.keys(stats.total)){
    for(const [a,b] of [[987,1499],[1499,1526]])
      assert.equal(s.slots.slice(a,b).reduce((n,x)=>n+x.value[policy],0),stats.total[policy]);
    const h=s.slots.slice(1566,1596).filter(x=>x.policy===policy);
    assert.equal(h.reduce((n,x)=>n+x.value*x.reads,0),stats.total[policy]);
    assert.equal(h.reduce((n,x)=>n+x.value,0),13824);
  }
  const visits=s.slots.slice(1550,1566);
  assert.equal(visits.reduce((n,x)=>n+x.value.stop,0),13824);
  assert.equal(visits.flatMap(x=>Object.values(x.value)).reduce((x,y)=>x+y),44040);
});
test('twins are indistinguishable until the weight bit, and then branch',async()=>{
  const s=await ready,a=f.sample(s,18,2,'final'),b=f.sample(s,27,6,'final');
  assert.deepEqual({...a,bit:0},b);
  const start=f.next(s,{final:a.final});assert.equal(start.ask,'mix');assert.equal(start.sequences.length,10);
  const shared={final:a.final,mix:a.mix};
  const mid=f.next(s,shared);assert.equal(mid.ask,'bit');assert.equal(mid.sequences.length,3);
  assert.deepEqual(f.next(s,{...shared,bit:1}).sequences,[18]);
  assert.equal(f.next(s,{...shared,bit:0}).ask,'firstB');
  assert.deepEqual(f.next(s,{...shared,bit:0,firstB:b.firstB}).sequences,[27]);
  assert.equal(f.next(s,{final:'#D8A8BA'}).ask,'firstA');
});
test('every initial question has the correct total future cost, including manual overrides',async()=>{
  const s=await ready,seen=new Set();
  for(let i=0;i<256;i++)for(let r=0;r<27;r++)for(const m of ['final','staged']){
    const v=f.sample(s,i,r,m);
    if(seen.has(v.final))continue;seen.add(v.final);
    const root=f.next(s,{final:v.final});
    for(const x of root.options){
      let total=root.count,n=0,count=0;
      const possible=x.sensor==='bit'?[0,1]:[...new Set(s.slots.slice(610,866).flatMap(row=>x.sensor==='mix'?
        [0,9,18].map(code=>prev.render(row.value,code).aMix):[row.value[0]]))];
      for(const value of possible){
        const child=f.next(s,{final:v.final,[x.sensor]:value});
        if(!child.count)continue;
        count+=child.count;n++;
        if(child.ask)total+=Math.min(...child.options.map(opt=>opt.cost));
      }
      assert.equal(n,x.outcomes);assert.equal(count,root.count);assert.equal(total,x.cost);
    }
  }
  assert.equal(seen.size,694);
});
test('invalid or impossible observations and upstream HOLD',async()=>{
  const s=await ready;
  assert.equal(f.next(s,{final:'#000000'}).status,'NONE');
  assert.equal(f.next(s,{final:'#FF994C',firstA:'#BC91FF'}).status,'NONE');
  for(const bad of [{},{final:'#BAD'},{final:'#FF994C',bit:2},{final:'#FF994C',recipe:3}])
    assert.throws(()=>f.next(s,bad),RangeError);
  assert.throws(()=>f.sample(s,-1,0,'final'),RangeError);
  const hold=await f.run(5,'+',8,[]);assert.equal(hold.status,'HOLD');assert.deepEqual(hold.slots,[]);
});
