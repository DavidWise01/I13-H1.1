/* Temporal chromatics · Icarium records the first incoming RGB and the final RGB.
   Chronology is defined only between the two inputs to the last blend. */
'use strict';
const Fib377=(()=>{
  const prev=typeof module!=='undefined'?require('./fibonacci-233.js'):Fib233;
  const address=i=>'0x'+i.toString(16).toUpperCase().padStart(2,'0');
  function channels(rgb){
    if(typeof rgb!=='string'||!/^#[0-9a-f]{6}$/i.test(rgb))throw RangeError('Expected #RRGGBB');
    return [1,3,5].map(i=>parseInt(rgb.slice(i,i+2),16));
  }
  const hex=arr=>'#'+arr.map(n=>n.toString(16).padStart(2,'0')).join('').toUpperCase();
  const delta=(a,b)=>Math.max(...a.map((v,i)=>Math.abs(v-b[i])));
  function modes(mode){
    if(!['final','staged','unknown'].includes(mode))throw RangeError('Unknown rounding method');
    return mode==='unknown'?['final','staged']:[mode];
  }
  function rows(state){
    if(state.slots.length!==377)throw RangeError('Expected 377 positions');
    return state.slots.slice(243,343);
  }
  // Only RGB observations and their error bound enter the lookup.
  function lookup(state,{first=null,last,mode='unknown',tolerance=0}){
    if(!Number.isInteger(tolerance)||tolerance<0||tolerance>255)throw RangeError('Invalid tolerance');
    const a=first===null?null:channels(first),b=channels(last),allowed=modes(mode);
    const matches=[];
    for(const r of rows(state)){
      if(a&&delta(a,channels(r.value.first))>tolerance)continue;
      const methods=allowed.filter(m=>delta(b,channels(r.value[m]))<=tolerance);
      if(methods.length)matches.push({address:r.address,path:r.path,methods});
    }
    return {status:matches.length===1?'UNIQUE':matches.length?'AMBIGUOUS':'NONE',
      paths:[...new Set(matches.map(m=>m.path))],matches};
  }
  // Compare different histories only. Their two rounding variants belong
  // to the same history, even when the two output colors differ.
  function separation(traces,mode){
    const encoded=traces.map(t=>modes(mode).map(m=>({m,
      v:[...channels(t.value.first),...channels(t.value[m])]})));
    let distance=Infinity,pair,methods,midpoint;
    for(let i=0;i<traces.length;i++)for(let j=i+1;j<traces.length;j++){
      for(const a of encoded[i])for(const b of encoded[j]){
        const d=delta(a.v,b.v);
        if(d>=distance)continue;
        distance=d;pair=[traces[i].address,traces[j].address];methods=[a.m,b.m];
        const mid=a.v.map((n,k)=>Math.floor((n+b.v[k])/2));
        midpoint={first:hex(mid.slice(0,3)),last:hex(mid.slice(3))};
      }
    }
    return {distance,guaranteed:Math.floor((distance-1)/2),overlap:Math.ceil(distance/2),
      pair,methods,midpoint};
  }
  function extend(state){
    if(!state.slots.length)return {...state,slots:[]};
    if(state.slots.length!==233)throw RangeError('Expected 233 positions');
    const source=state.slots.slice(89,144),byPair=new Map(),inputs=new Map();
    for(const r of source){
      const trace=prev.trace(state,r.address);
      for(const p of trace.inputs)inputs.set(p.address,p);
      byPair.set(r.source.slice().sort().join(),r);
    }
    if(inputs.size!==10||byPair.size!==55)throw RangeError('Incomplete palette');
    const palette=[...inputs.values()].sort((a,b)=>Number(a.address)-Number(b.address))
      .map((p,i)=>({address:address(233+i),group:'Input',source:p.address,
        label:p.label,value:p.rgb,origins:p.origins}));
    const traces=[];
    for(const a of palette)for(const b of palette){
      const p=byPair.get([a.source,b.source].sort().join());
      if(!p)throw RangeError('Missing parent path');
      traces.push({address:address(243+traces.length),group:'Ordered history',
        label:a.label+' → '+b.label,source:[a.address,b.address],path:p.address,
        value:{first:a.value,final:p.value,staged:p.staged}});
    }
    const checks=state.slots.slice(199,232).map((g,i)=>{
      const matches=traces.filter(r=>r.value[g.mode]===g.rgb);
      const paths=[...new Set(matches.map(r=>r.path))];
      if(paths.length!==g.value.length||!paths.every(id=>g.value.includes(id)))
        throw RangeError('Ambiguous colors do not match the original paths');
      return {address:address(343+i),group:'Earlier ambiguity',source:g.address,label:g.label,
        value:{paths:paths.length,orders:matches.map(r=>r.address),
          resolved:new Set(matches.map(r=>r.value.first)).size===matches.length}};
    });
    const result={address:address(376),group:'Summary',label:'Two observations',value:{}};
    const out={...state,slots:state.slots.concat(palette,traces,checks,result)};
    for(const mode of ['final','staged','unknown']){
      let endOnly=0,both=0;
      for(const r of traces){
        const exact=modes(mode).map(m=>({last:r.value[m],mode}));
        if(exact.every(q=>lookup(out,q).status==='UNIQUE'))endOnly++;
        if(exact.every(q=>lookup(out,{...q,first:r.value.first}).status==='UNIQUE'))both++;
      }
      result.value[mode]={endOnly,both,...separation(traces,mode)};
    }
    return out;
  }
  async function run(x,op,y,reports){return extend(await prev.run(x,op,y,reports));}
  return Object.freeze({extend,run,lookup});
})();
if(typeof module!=='undefined')module.exports=Fib377;
