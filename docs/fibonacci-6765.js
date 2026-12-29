/* I-13 · Unmapped vectors. Operators remain the original eight.
   Only a retained intermediate can be outside the operator vocabulary. */
'use strict';
const Fib6765=(()=>{
  const prev=typeof module!=='undefined'?require('./fibonacci-4181.js'):Fib4181;
  const valid=(v,msg)=>{if(!v)throw RangeError(msg);};
  const id=n=>Number.isInteger(n)&&n>=0&&n<8;
  const addr=n=>'0x'+n.toString(16).toUpperCase();
  const key=v=>v.join(',');
  const equal=(a,b)=>Array.isArray(a)&&a.length===b.length&&b.every((v,i)=>v===a[i]);
  const ops=Array.from({length:8},(_,i)=>prev.direct(i,i,i).target);
  const core=v=>ops.findIndex(o=>equal(v,o));
  const sum=v=>v.reduce((a,b)=>a+b,0);
  function depth(v){
    valid(Array.isArray(v)&&v.length===5&&[0,1,2,3,4].every(i=>Number.isSafeInteger(v[i])&&Math.abs(v[i])<=Number.MAX_SAFE_INTEGER/8)
      &&sum(v.slice(0,4))===1,'Expected four integer identity coordinates summing to 1 and an integer polarity');
    return Math.max(sum(v.slice(0,4).map(n=>Math.max(0,-n))),-v[4],v[4]-1);
  }
  function translate(v,a,b){
    valid(id(a)&&id(b),'Expected two operator indices');
    depth(v);
    const out=v.map((x,i)=>x+ops[b][i]-ops[a][i]);
    depth(out);return out;
  }
  function returns(v){
    depth(v);
    const result=[];
    for(let a=0;a<8;a++)for(let b=0;b<8;b++){
      const to=core(translate(v,a,b));
      if(to!==-1)result.push({a,b,to});
    }
    return result;
  }
  function replay(a,b,c,x){
    const old=prev.route(a,b,c,x);
    const middle=old.first.target.slice(),end=translate(middle,b,c);
    valid(equal(end,old.shortcut.target),'Chained vector mismatch');
    const output=core(end);
    return {a,b,c,x,middle,end,strict:old.status,result:output===-1?null:output,
      status:output===-1?'unmapped':old.status==='complete'?'complete':'recovered'};
  }
  function extend(s){
    if(!s.slots.length)return {...s,slots:[]};
    valid(s.slots.length===4181,'Expected 4181 positions');
    const extra=[];
    function add(group,value){
      const row={address:addr(4181+extra.length),group,value};
      extra.push(row);return row;
    }
    const states=new Map(),unmapped=[],changes=new Map();
    function remember(vector,address,parent=null,back=null){
      const state={vector:vector.slice(),address,parent,back,level:depth(vector)};
      states.set(key(vector),state);return state;
    }
    ops.forEach((v,i)=>{
      const o=s.slots[26+i];
      valid(equal(o.vector,v)&&Number(o.address)===26+i,'Operator mismatch');
      remember(v,o.address);
      ops.forEach((b,j)=>changes.set(key(b.map((x,k)=>x-v[k])),[i,j]));
    });
    const one=new Map();
    for(let j=0;j<512;j++){
      const row=s.slots[2584+j],t=row.value;
      const a=j>>6,b=(j>>3)&7,x=j&7;
      const expected=prev.direct(a,b,x);
      valid(row.group==='Transfer'&&row.address===addr(2584+j)&&t.a===a&&t.c===b&&t.x===x&&
        t.d===expected.d&&equal(t.target,expected.target)&&equal(t.offset,expected.offset),'Altered 4181 transfer');
      if(t.d!==null)continue;
      const v=t.target.slice();
      valid(depth(v)===1&&equal(translate(v,b,a),ops[x]),'Inverse failed');
      const event=add('Unmapped transfer',{source:row.address,a,b,x,vector:v,inverse:[b,a]});
      unmapped.push(event);
      if(!one.has(key(v)))one.set(key(v),[]);
      one.get(key(v)).push(event);
    }
    const destinations={},families={identity:0,polarity:0,both:0};
    for(const events of one.values()){
      const {vector:v,x,inverse}=events[0].value;
      const choices=returns(v),distinct=[...new Set(choices.map(r=>r.to))].sort((a,b)=>a-b);
      const family=Math.min(...v.slice(0,4))<0?(v[4]<0||v[4]>1?'both':'identity'):'polarity';
      families[family]++;
      destinations[distinct.length]=(destinations[distinct.length]||0)+1;
      const row=add('First layer',{vector:v.slice(),family,events:events.map(e=>e.address),choices,distinct});
      remember(v,row.address,s.slots[26+x].address,inverse);
      for(const e of events)e.value.state=row.address;
    }
    valid(unmapped.length===344&&one.size===104&&changes.size===39,'Unexpected first layer');
    for(const p of [...states.values()].filter(t=>t.level===1))for(const [a,b] of changes.values()){
      const v=translate(p.vector,a,b);
      if(states.has(key(v)))continue;
      valid(depth(v)===2,'Unexpected distance');
      const row=add('Second layer',{vector:v,from:p.address,move:[a,b]});
      remember(v,row.address,p.address,[b,a]);
    }
    valid(states.size===552,'Unexpected second layer');
    const routeCounts={complete:0,recovered:0,unmapped:0};
    for(const event of unmapped)event.value.recoveries=[];
    const eventsBySource=new Map(unmapped.map(e=>[e.value.source,e]));
    for(let j=0;j<512;j++)for(let x=0;x<8;x++){
      const row=s.slots[3096+j],a=j>>6,b=(j>>3)&7,c=j&7;
      const r=replay(a,b,c,x);
      valid(row.group==='Routes'&&row.value[x].status===r.strict&&row.value[x].result===(r.status==='complete'?r.result:null),'Altered route');
      routeCounts[r.status]++;
      if(r.status==='recovered'){
        const event=eventsBySource.get(addr(2584+64*a+8*b+x));
        const recovered=add('Recovered route',{event:event.address,route:row.address,x,c,result:r.result});
        event.value.recoveries.push(recovered.address);
      }
    }
    valid(routeCounts.recovered===584,'Unexpected route count');
    const third=new Set(),flows=Array.from({length:3},()=>[0,0,0,0]);
    const byAddress=new Map([...states.values()].map(t=>[t.address,t]));
    for(const t of states.values()){
      const counts=[0,0,0,0];
      for(const [a,b] of changes.values()){
        const v=translate(t.vector,a,b),d=depth(v);
        if(d===3)third.add(key(v));
        else valid(states.get(key(v))?.level===d,'Missing reachable state');
        counts[d]++;flows[t.level][d]++;
      }
      add('Transition profile',{state:t.address,level:t.level,counts});
    }
    for(const t of states.values()){
      let current=t;
      const path=[];
      while(current.parent){
        const parent=byAddress.get(current.parent);
        valid(parent?.level===current.level-1&&equal(translate(current.vector,...current.back),parent.vector),'Invalid return path');
        path.push({move:current.back.slice(),to:parent.address});current=parent;
      }
      valid(path.length===t.level&&core(current.vector)!==-1,'Return distance mismatch');
      add('Shortest return',{state:t.address,path});
    }
    add('Vector families',families);
    add('Return destinations',destinations);
    add('Distinct offset flows',flows);
    add('Retained route outcomes',routeCounts);
    add('Layer sizes',[8,one.size,states.size-one.size-8,third.size]);
    add('Exact reversals',{count:unmapped.length,offsets:changes.size});
    add('Repeated transfer',{a:0,b:2,x:0,examples:[0,1,2,3,4].map(n=>[1-n,n,0,0,0])});
    add('Summary',{transfers:unmapped.length,distinct:one.size,returned:one.size,unique:destinations[1],recovered:routeCounts.recovered,closed:false});
    valid(extra.length===2584,'Unexpected address count');
    return {...s,slots:s.slots.concat(extra)};
  }
  async function run(x,op,y,reports){return extend(await prev.run(x,op,y,reports));}
  return Object.freeze({run,extend,depth,translate,returns,replay});
})();
if(typeof module!=='undefined')module.exports=Fib6765;
