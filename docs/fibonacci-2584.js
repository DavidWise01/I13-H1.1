/* Light and shadow. RGB tracks identity, an independent orientation
   probe tracks polarity. Each turn reading keeps only sign(x), sign(y). */
'use strict';
const Fib2584=(()=>{
  const node=typeof module!=='undefined';
  const jane=node?require('./fibonacci-1597.js'):Fib1597;
  const rotations=node?require('./fibonacci-89.js'):Fib89;
  const planes=Object.freeze(['12','23','12','23']);
  const seed=Object.freeze([1,2,3]);
  const valid=(ok,reason)=>{if(!ok)throw RangeError(reason);};
  const address=n=>'0x'+n.toString(16).toUpperCase();
  const sign=x=>x===1||x===-1;
  const steps=m=>[1,2,3,4].filter(t=>m&(1<<(t-1)));
  function trace(pattern){
    valid(Number.isInteger(pattern)&&pattern>=0&&pattern<16,'Expected a four-bit pattern');
    const signs=planes.map((_,i)=>pattern&(8>>i)?-1:1);
    let v=seed;
    const vectors=planes.map((plane,i)=>v=rotations.turn(plane,signs[i],v));
    const readings=vectors.map(([x,y])=>[Math.sign(x),Math.sign(y)]);
    return {pattern,signs,vectors,readings};
  }
  const traces=Array.from({length:16},(_,p)=>trace(p));
  const key=(row,t)=>row.readings[t-1].join();
  function partition(rows,t){
    const parts=new Map();
    for(const row of rows){
      const k=key(row,t);
      if(!parts.has(k))parts.set(k,[]);
      parts.get(k).push(row);
    }
    return parts;
  }
  function polarity(observed){
    valid(observed&&typeof observed==='object'&&!Array.isArray(observed),'Expected turn readings');
    const entries=Object.entries(observed);
    for(const [t,v] of entries)valid(/^[1234]$/.test(t)&&Array.isArray(v)&&v.length===2&&sign(v[0])&&sign(v[1]),'Expected a turn number and two signs');
    const rows=traces.filter(r=>entries.every(([t,v])=>key(r,t)===v.join()));
    const options=[];
    if(rows.length>1)for(let t=1;t<=4;t++){
      if(Object.hasOwn(observed,t))continue;
      const counts=Array.from(partition(rows,t).values(),g=>g.length);
      options.push({turn:t,worst:Math.max(...counts)});
    }
    options.sort((a,b)=>a.worst-b.worst||b.turn-a.turn);
    return {patterns:rows.map(r=>r.pattern),ask:options[0]?.turn??null,options};
  }
  function operators(s,i,p){
    valid(Number.isInteger(i)&&i>=0&&i<256,'Expected a sequence');
    const signs=trace(p).signs;
    return s.slots[610+i].leaves.map((id,j)=>{
      const universe=s.slots[Number(id)];
      valid(universe?.group==='Universe','Missing universe');
      return universe.value[Number(signs[j]===-1)];
    });
  }
  const models=new WeakMap();
  function source(s){
    valid(s&&[1597,2584].includes(s.slots?.length),'Expected 1597 or 2584 positions');
    if(s.slots.length===1597)return s;
    if(!models.has(s))models.set(s,{slots:s.slots.slice(0,1597)});
    return models.get(s);
  }
  // No pattern, recipe, sequence ID or unobserved coordinates enter this call.
  function next(s,identity,turns={}){
    const a=jane.next(source(s),identity),b=polarity(turns);
    const count=a.sequences.length*b.patterns.length;
    const status=count===0?'NONE':count===1?'UNIQUE':'ASK';
    const ask=status!=='ASK'?null:a.ask??('turn'+b.ask);
    return {status,ask,count,sequences:a.sequences,patterns:b.patterns,options:b.options,
      answer:count===1?operators(s,a.sequences[0],b.patterns[0]):null};
  }
  function sample(s,i,r,m,p){
    return {identity:jane.sample(source(s),i,r,m),turns:trace(p).readings};
  }
  function extend(s){
    if(!s.slots.length)return {...s,slots:[]};
    valid(s.slots.length===1597,'Expected the Jane model');
    const extra=[];
    function add(group,value,source){
      const entry={address:address(1597+extra.length),group,value};
      if(source!==undefined)entry.source=source;
      extra.push(entry);return entry;
    }
    for(const t of traces)add('Signed turns',trace(t.pattern));
    const census=[];
    for(let m=0;m<16;m++){
      const turns=steps(m);
      const groups=new Map();
      for(const row of traces){
        const k=turns.map(t=>key(row,t)).join('/');
        if(!groups.has(k))groups.set(k,[]);
        groups.get(k).push(row.pattern);
      }
      const sizes=Array.from(groups.values(),v=>v.length);
      const result={turns,distinct:groups.size,worst:Math.max(...sizes),unique:sizes.filter(n=>n===1).length};
      census.push(result);
      add('Turn subset',result);
    }
    const routes=traces.map(row=>{
      const seen={},route=[];
      let choice=polarity(seen);
      while(choice.ask!==null){
        const t=choice.ask;
        route.push(t);seen[t]=row.readings[t-1];choice=polarity(seen);
      }
      valid(choice.patterns.length===1&&choice.patterns[0]===row.pattern,'Polarity recovery failed');
      return {route,pattern:choice.patterns[0]};
    });
    const signatures=new Set(),colors=new Map();
    let renderings=0,correct=0,identityReads=0,worst=0;
    for(let i=0;i<256;i++){
      const codes=traces.map(row=>operators(s,i,row.pattern));
      for(const code of codes){
        valid(code.every(id=>s.slots[Number(id)]?.group==='Reading'),'Missing signed operator');
        signatures.add(code.join());
      }
      add('Signed sequences',codes,s.slots[610+i].address);
      for(let r=0;r<27;r++)for(const method of ['final','staged']){
        const sample=jane.sample(s,i,r,method),observed={final:sample.final};
        let a=jane.next(s,observed);
        const start=a.sequences.length;
        while(a.ask!==null){
          valid(!Object.hasOwn(observed,a.ask),'Repeated question');
          observed[a.ask]=sample[a.ask];a=jane.next(s,observed);
        }
        valid(a.status==='UNIQUE'&&a.sequences[0]===i,'Identity recovery failed');
        const n=Object.keys(observed).length;
        if(!colors.has(sample.final))colors.set(sample.final,{rgb:sample.final,identities:start,renderings:0,signed:0,reads:0});
        const color=colors.get(sample.final);color.renderings++;identityReads+=n;renderings++;
        for(const [p,answer] of routes.entries()){
          const got=codes[answer.pattern],wanted=codes[p];
          valid(got.every((x,j)=>x===wanted[j]),'Signed sequence mismatch');
          correct++;color.signed++;color.reads+=n+answer.route.length;
          worst=Math.max(worst,n+answer.route.length);
        }
      }
    }
    const prior=s.slots[1596].value;
    valid(colors.size===694&&renderings===prior.renderings&&identityReads===prior.total.jane&&
      signatures.size===4096&&correct===renderings*16,'Inconsistent Jane census');
    for(const rgb of [...colors.keys()].sort())add('Final color',colors.get(rgb));
    add('Probe',{seed:[...seed],planes:[...planes],measured:['sign(x)','sign(y)']});
    add('Unique subsets',census.filter(v=>v.unique===16).map(v=>v.turns));
    add('Jane turn routes',routes.map(v=>v.route));
    add('Observation totals',{identity:identityReads*16,orientation:routes.reduce((n,v)=>n+v.route.length,0)*renderings,worst});
    add('Summary',{sequences:signatures.size,cases:signatures.size*27,renderings:renderings*16,correct,
      colors:colors.size,finalOnly:census[8].worst,midpointAndFinal:census[10].worst});
    valid(extra.length===987,'Address count mismatch');
    const out={...s,slots:s.slots.concat(extra)};
    models.set(out,s);
    return out;
  }
  async function run(x,op,y,reports){return extend(await jane.run(x,op,y,reports));}
  return Object.freeze({run,extend,trace,polarity,sample,next,operators,seed,planes});
})();
if(typeof module!=='undefined')module.exports=Fib2584;
