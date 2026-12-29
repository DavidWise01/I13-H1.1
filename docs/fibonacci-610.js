/* TOPH · Reconstruct the two branches of a balanced, four-leaf blend.
   Internal order is a hypothesis until a reading distinguishes it. */
'use strict';
const Fib610=(()=>{
  const prev=typeof module!=='undefined'?require('./fibonacci-377.js'):Fib377;
  const hex=n=>'0x'+n.toString(16).toUpperCase().padStart(2,'0');
  const fields=['aMix','aFirst','bFirst'];
  const methods=['final','staged'];
  const required=(v,msg)=>{if(!v)throw RangeError(msg);};
  const equal=(a,b)=>a.length===b.length&&a.every((v,i)=>v===b[i]);
  function channels(rgb){
    required(typeof rgb==='string'&&/^#[0-9a-f]{6}$/i.test(rgb),'Expected #RRGGBB');
    return [1,3,5].map(i=>parseInt(rgb.slice(i,i+2),16));
  }
  function roots(s){
    return s.slots.slice(35,39).map((u,i)=>({address:u.address,name:u.label,
      affinity:s.slots[47+2*i].value,rgb:s.slots[39+2*i].rgb}));
  }
  // Follow actual source links, stopping at a universe. Only the representation
  // of a pure input repeats its leaf, so every branch spans two quarter-shares.
  function trace(state,id){
    const row=state.slots[Number(id)];
    required(row&&row.address===id,'Invalid address');
    if(row.group==='Universe')return [row.address];
    const allowed={Input:['Universe','Blend'],Blend:['Universe'],'Ordered history':['Input']};
    const parents=Array.isArray(row.source)?row.source:[row.source];
    required(allowed[row.group]&&parents.length===(row.group==='Input'?1:2),'Unexpected node');
    const leaves=parents.flatMap(p=>{
      required(allowed[row.group].includes(state.slots[Number(p)]?.group),'Invalid parent');
      return trace(state,p);
    });
    return row.group==='Input'&&leaves.length===1?[...leaves,...leaves]:leaves;
  }
  function expand(state){
    required(state.slots.length===610,'Expected 610 positions');
    const result=[];
    for(const t of state.slots.slice(409,509)){
      const r=state.slots[Number(t.source)];
      for(const a of t.value.left)for(const b of t.value.right){
        const x=state.slots[Number(a)],y=state.slots[Number(b)];
        result.push({history:r.address,path:r.path,branches:[a,b],leaves:[...x.source,...y.source],
          aFirst:x.value.first,bFirst:y.value.first,aMix:r.value.first,
          final:r.value.final,staged:r.value.staged});
      }
    }
    return result;
  }
  // RGB-only matching. Deliberately exclude hidden leaf IDs and path addresses.
  function lookup(state,query){
    const {mode='unknown',tolerance=0,last}=query;
    required([...methods,'unknown'].includes(mode)&&Number.isInteger(tolerance)&&tolerance>=0&&tolerance<=255,'Invalid observation settings');
    const targets=fields.filter(k=>query[k]!=null).map(k=>[k,channels(query[k])]);
    const target=channels(last);
    function fits(rgb,t){return channels(rgb).every((c,i)=>Math.abs(c-t[i])<=tolerance);}
    const matches=expand(state).filter(row=>targets.every(([k,t])=>fits(row[k],t))&&
      methods.some(m=>(mode==='unknown'||mode===m)&&fits(row[m],target)));
    const count=key=>new Set(matches.map(key)).size;
    return {matches,orders:count(r=>r.history),paths:count(r=>r.path),
      compositions:count(r=>r.leaves.slice().sort().join()),
      status:matches.length===1?'UNIQUE':matches.length?'AMBIGUOUS':'NONE'};
  }
  function observe(row,mask,method='final'){
    required(Number.isInteger(mask)&&mask>=0&&mask<=7&&methods.includes(method),'Unknown observation');
    const q={last:row[method]};
    fields.forEach((k,i)=>{if(mask&(1<<i))q[k]=row[k];});
    return q;
  }
  // Count distinct ordered leaves per observable signature. Unknown rounding
  // requires the history to be unique under either possible emitted RGB.
  function census(rows,mask,mode){
    const variants=mode==='unknown'?methods:[mode],buckets=new Map();
    const keys=rows.map((r,i)=>variants.map(m=>{
      const key=Object.values(observe(r,mask,m)).join('/');
      if(!buckets.has(key))buckets.set(key,new Set());
      buckets.get(key).add(i);return key;
    }));
    const sizes=keys.map(list=>Math.max(...list.map(key=>buckets.get(key).size)));
    return {unique:sizes.filter(n=>n===1).length,worst:Math.max(...sizes)};
  }
  function extend(s){
    if(!s.slots.length)return {...s,slots:[]};
    required(s.slots.length===377,'Expected 377 positions');
    const base=roots(s),inputs=s.slots.slice(233,243),pairs=new Map();
    for(const p of inputs){
      const leaves=trace(s,p.address),key=leaves.slice().sort().join();
      required(!pairs.has(key)&&equal(p.origins,leaves.map(a=>s.slots[Number(a)].label)),'Bad root record');
      pairs.set(key,p);
    }
    const branches=[];
    for(const role of ['A','B'])for(const a of base)for(const b of base){
      const source=[a.address,b.address],input=pairs.get(source.slice().sort().join());
      required(input,'Missing input');
      branches.push({address:hex(377+branches.length),group:'Branch '+role,
        label:a.name+' → '+b.name,source,value:{first:a.rgb,mix:input.value,input:input.address}});
    }
    const trees=[],trials=[];
    for(const [i,r] of s.slots.slice(243,343).entries()){
      const leaves=trace(s,r.address),path=s.slots[Number(r.path)];
      const parents=r.source.map(a=>s.slots[Number(a)]);
      const shares=base.map(u=>leaves.filter(a=>u.address===a).length);
      required(path?.group==='Mixing path'&&equal(shares,path.shares)&&
        equal(parents.map(p=>p.source).sort(),path.source.slice().sort())&&
        r.value.first===parents[0].value&&r.value.final===path.value&&r.value.staged===path.staged,'Bad history');
      const [left,right]=r.source.map((id,j)=>branches.filter(b=>b.group==='Branch '+(j?'B':'A')&&b.value.input===id).map(b=>b.address));
      trees.push({address:hex(409+i),group:'Ancestry',label:r.label,source:r.address,value:{shares,left,right}});
      trials.push({address:hex(509+i),group:'Order counts',label:r.label,source:hex(409+i),
        value:{parents:left.length*right.length,plusA:right.length,plusB:left.length,both:1}});
    }
    const last={address:hex(609),group:'Summary',label:'Root recovery',value:{}};
    const out={...s,slots:s.slots.concat(branches,trees,trials,last)};
    const rows=expand(out);
    required(rows.length===256&&new Set(rows.map(r=>r.leaves.join())).size===256,'Incomplete ancestry');
    for(const mode of [...methods,'unknown']){
      last.value[mode]=Array.from({length:8},(_,mask)=>({mask,...census(rows,mask,mode)}));
    }
    return out;
  }
  async function run(x,op,y,reports){return extend(await prev.run(x,op,y,reports));}
  return Object.freeze({roots,trace,extend,run,expand,observe,lookup});
})();
if(typeof module!=='undefined')module.exports=Fib610;
