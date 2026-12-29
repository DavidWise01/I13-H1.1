/* I-13 · King / Queen. Reuse the exact, partial transfer from 34.
   A, B, C and X are ordered positions from a signed sequence at 2584. */
'use strict';
const Fib4181=(()=>{
  const node=typeof module!=='undefined';
  const prev=node?require('./fibonacci-2584.js'):Fib2584;
  const semantics=node?require('./fibonacci-34.js'):Fib34;
  const ids=Array.from({length:8},(_,i)=>i);
  const address=n=>'0x'+n.toString(16).toUpperCase();
  const index=(a,c,x)=>64*a+8*c+x;
  const valid=(ok,msg)=>{if(!ok)throw RangeError(msg);};
  const labels=['same','polarity','identity','both'];
  const count=()=>({same:0,polarity:0,identity:0,both:0,unmapped:0});
  const group=(x,d)=>d===null?'unmapped':labels[2*Number((x>>1)!==(d>>1))+Number(x%2!==d%2)];
  function direct(a,c,x){
    const {d,offset,target}=semantics.transfer(a,c,x);
    return {a,c,x,d,offset,target,change:group(x,d)};
  }
  function route(a,b,c,x){
    const shortcut=direct(a,c,x),first=direct(a,b,x);
    const second=first.d===null?null:direct(b,c,first.d);
    const result=second?.d??null;
    if(result!==null)valid(result===shortcut.d,'Route disagrees with endpoint');
    const status=result!==null?'complete':shortcut.d!==null?'directOnly':'unmapped';
    return {shortcut,first,second,result,status,blockedAt:first.d===null?1:result===null?2:null};
  }
  function lookup(s,a,b,c,x){
    if(!s.slots.length)return {status:'HOLD',reason:s.reason};
    valid(s.slots.length===4181,'Expected 4181 positions');
    const r=route(a,b,c,x);
    const choice=s.slots[3608+index(a,c,x)].value;
    const source=s.slots[3096+index(a,b,c)].value[x];
    return {...r,via:choice.via.slice(),source:{...source},frame:s.status};
  }
  function extend(s){
    if(!s.slots.length)return {...s,slots:[]};
    valid(s.slots.length===2584,'Expected 2584 positions');
    const ops=s.slots.slice(26,34),extra=[];
    const add=(group,value)=>extra.push({address:address(2584+extra.length),group,value});
    const opIds=new Map(ops.map((o,i)=>[o.address,i]));
    for(const [i,o] of ops.entries())valid(o.address===address(26+i)&&o.group==='Reading'&&
      JSON.stringify(o.vector)===JSON.stringify(semantics.vector(i)),'Operator vector mismatch');
    // Look up each A,B,C,X by the original signed sequence and pattern.
    const sources=new Map();
    for(const [i,record] of s.slots.slice(1629,1885).entries()){
      valid(record.group==='Signed sequences'&&record.address===address(1629+i)&&record.value.length===16,'Invalid sequence group');
      record.value.forEach((terms,p)=>{
        const actual=prev.operators(s,i,p);
        valid(terms.length===4&&actual.every((v,j)=>v===terms[j]&&opIds.has(v)),'Inconsistent signed sequence');
        sources.set(terms.map(id=>opIds.get(id)).join(),{sequence:record.address,pattern:p});
      });
    }
    valid(sources.size===4096,'Incomplete signed vocabulary');
    const directCounts=count(),completeCounts=count(),lostCounts=count();
    const byName=Array.from({length:16},count),bySign=Array.from({length:4},count);
    const offsets=new Map(),entries=[];
    let reversed=0;
    for(const a of ids)for(const c of ids)for(const x of ids){
      const t=direct(a,c,x),key=t.offset.join();
      if(!offsets.has(key))offsets.set(key,{offset:t.offset.slice(),relations:[],map:[]});
      const bucket=offsets.get(key);
      if(x===0)bucket.relations.push([a,c]);
      if(bucket.relations.length===1)bucket.map.push(t.d);
      else valid(bucket.map[x]===t.d,'Inconsistent shared offset');
      for(const table of [directCounts,byName[4*(a>>1)+(c>>1)],bySign[2*(a%2)+c%2]])table[t.change]++;
      if(t.d!==null){
        valid(direct(c,a,t.d).d===x,'Inverse mismatch');
        reversed++;
      }
      entries.push(t);add('Transfer',t);
    }
    const bridges=entries.map(()=>[]);
    const routes={complete:0,directOnly:0,unmapped:0},stops={first:0,second:0};
    for(const a of ids)for(const b of ids)for(const c of ids){
      const record=[];
      for(const x of ids){
        const r=route(a,b,c,x);
        routes[r.status]++;
        if(r.status==='complete'){
          completeCounts[r.shortcut.change]++;
          bridges[index(a,c,x)].push(b);
        }else{
          stops[r.blockedAt===1?'first':'second']++;
          if(r.status==='directOnly')lostCounts[r.shortcut.change]++;
        }
        record.push({...sources.get([a,b,c,x].join()),first:r.first.d,result:r.result,status:r.status});
      }
      add('Routes',record);
    }
    const histogram={};
    for(const [j,via] of bridges.entries()){
      const {a,c,d}=entries[j];
      valid(d===null?!via.length:via.includes(a)&&via.includes(c),'Invalid intermediate set');
      histogram[via.length]=(histogram[via.length]||0)+1;
      add('Intermediate choices',{transfer:address(2584+j),via});
    }
    valid(offsets.size===39,'Unexpected offset vocabulary');
    for(const item of offsets.values())add('Offset',item);
    byName.forEach((counts,i)=>add('Identity pair',{from:i>>2,to:i%4,counts}));
    bySign.forEach((counts,i)=>add('Polarity pair',{from:i>>1,to:i%2,counts}));
    add('Reverse and route checks',{reversed,stops,histogram,completeCounts,lostCounts});
    add('Summary',{direct:directCounts,routes,offsets:offsets.size,signedSequences:sources.size});
    valid(extra.length===1597,'Address count mismatch');
    return {...s,slots:s.slots.concat(extra)};
  }
  async function run(x,op,y,reports){return extend(await prev.run(x,op,y,reports));}
  return Object.freeze({direct,route,lookup,extend,run});
})();
if(typeof module!=='undefined')module.exports=Fib4181;
