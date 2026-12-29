/* I-13 Factory · Chromatic memory within the fixed set of 55 unordered paths. */
'use strict';
const Fib233=(()=>{
  const prev=typeof module!=='undefined'?require('./fibonacci-144.js'):Fib144;
  const address=i=>'0x'+i.toString(16).toUpperCase().padStart(2,'0');
  const fields=Object.freeze({final:'value',staged:'staged'});
  function channels(rgb){
    if(typeof rgb!=='string'||!/^#[a-f0-9]{6}$/i.test(rgb))throw RangeError('Use six hex digits after #');
    return [1,3,5].map(k=>parseInt(rgb.slice(k,k+2),16));
  }
  function distance(x,y){return Math.max(...x.map((n,i)=>Math.abs(n-y[i])));}
  function rows(s){
    if(![144,233].includes(s.slots.length))throw RangeError('Expected 144 or 233 positions');
    return s.slots.slice(89,144);
  }
  // The query sees just RGB and the chosen measurement assumptions.
  // No address, original weights, or other hidden information selects the winner.
  function lookup(s,rgb,mode='final',tolerance=0){
    if(!['final','staged','unknown'].includes(mode)||![0,1].includes(tolerance))
      throw RangeError('Unknown measurement settings');
    const target=channels(rgb),matches=[];
    for(const r of rows(s)){
      const methods=[];
      for(const [method,field] of Object.entries(fields)){
        if(mode!=='unknown'&&method!==mode)continue;
        const difference=distance(channels(r[field]),target);
        if(difference<=tolerance)methods.push({method,rgb:r[field],difference});
      }
      if(methods.length)matches.push({address:r.address,methods});
    }
    const compositions=new Set(matches.map(m=>s.slots[Number(m.address)].shares.join())).size;
    return {rgb:rgb.toUpperCase(),mode,tolerance,matches,compositions,
      status:matches.length===0?'NONE':matches.length===1?'UNIQUE':'AMBIGUOUS'};
  }
  function extend(s){
    if(!s.slots.length)return {...s,slots:[]};
    if(s.slots.length!==144)throw RangeError('Expected 144 positions');
    const original=rows(s);
    const replay=prev.extend({...s,slots:s.slots.slice(0,89)}).slots.slice(89);
    for(const [i,r] of original.entries()){
      if(!Object.keys(replay[i]).every(k=>JSON.stringify(r[k])===JSON.stringify(replay[i][k])))
        throw RangeError('Path does not match its sources');
    }
    const summary={},groups=[];
    const records=original.map((r,i)=>({address:address(144+i),group:'History',label:r.label,
      source:r.address,parents:r.source.slice(),shares:r.shares.slice(),value:{}}));
    for(const [mode,field] of Object.entries(fields)){
      const byColor=new Map();
      for(const r of original){
        if(!byColor.has(r[field]))byColor.set(r[field],[]);
        byColor.get(r[field]).push(r.address);
      }
      const counts={colors:byColor.size,unique:0,ambiguousColors:0,withinOne:0,shareMatches:0};
      for(const [rgb,paths] of byColor){
        if(paths.length===1)counts.unique++;
        else{
          counts.ambiguousColors++;
          groups.push({address:address(199+groups.length),group:'Ambiguous RGB',label:mode+' '+rgb,
            mode,rgb,value:paths.slice()});
        }
      }
      for(const [i,r] of original.entries()){
        const near=lookup(s,r[field],mode,1);
        const exact=byColor.get(r[field]);
        if(near.matches.length===1)counts.withinOne++;
        if(new Set(exact.map(a=>s.slots[Number(a)].shares.join())).size===1)counts.shareMatches++;
        records[i].value[mode]={rgb:r[field],exact:exact.slice(),withinOne:near.matches.map(m=>m.address)};
      }
      summary[mode]=counts;
    }
    // This address map is specific to the four fixed colors in experiment 04.
    if(groups.length!==33)throw RangeError('Palette changes require a new address map');
    const last={address:address(232),group:'Summary',label:'RGB lookup',value:summary};
    return {...s,slots:s.slots.concat(records,groups,last)};
  }
  function trace(s,id){
    const r=rows(s).find(row=>row.address===id);
    if(!r)throw RangeError('Unknown mixing path');
    const palette=prev.palette({slots:s.slots.slice(0,144)});
    const inputs=r.source.map(a=>{
      const p=palette.find(x=>x.address===a);
      return {...p,origins:p.parts.map(i=>palette[i].name)};
    });
    return {address:id,inputs,shares:r.shares.slice(),final:r.value,staged:r.staged};
  }
  async function run(x,op,y,reports){return extend(await prev.run(x,op,y,reports));}
  return Object.freeze({lookup,trace,extend,run});
})();
if(typeof module!=='undefined')module.exports=Fib233;
