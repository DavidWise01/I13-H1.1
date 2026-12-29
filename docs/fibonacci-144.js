/* I-13 Factory · Trace two equal parts back to four base-color shares. */
'use strict';
const Fib144=(()=>{
  const f=typeof module!=='undefined'?require('./fibonacci-89.js'):Fib89;
  const address=n=>'0x'+n.toString(16).toUpperCase().padStart(2,'0');
  function palette({slots}){
    if(![89,144].includes(slots.length))throw RangeError('Expected 89 or 144 positions');
    const base=slots.slice(35,39).map((s,i)=>{
      const color=slots[39+2*i],affinity=slots[47+2*i];
      if(s.address!==address(35+i)||color.universe!==s.address||affinity.universe!==s.address||
         color.rgb!==slots[40+2*i].rgb||affinity.value!==slots[48+2*i].value)
        throw RangeError('Inconsistent universe');
      return {address:s.address,name:s.label,label:affinity.value,rgb:color.rgb,parts:[i,i]};
    });
    const blends=slots.slice(83,89).map(s=>{
      const parts=s.source.map(a=>base.findIndex(b=>b.address===a));
      if(parts.length!==2||parts[0]<0||parts[1]<=parts[0]||
        s.value!==f.mix(base[parts[0]].rgb,base[parts[1]].rgb))throw RangeError('Inconsistent blend');
      return {address:s.address,label:s.label,rgb:s.value,parts};
    });
    if(new Set(blends.map(b=>b.parts.join())).size!==6)throw RangeError('Duplicate blend');
    return base.concat(blends);
  }
  // Sum in fixed universe order. No intermediate 8-bit color in this calculation.
  function linear(n){const t=n/255;return t<=.04045?t/12.92:((t+.055)/1.055)**2.4;}
  function encode(t){return Math.round(255*(t<=.0031308?12.92*t:1.055*t**(1/2.4)-.055));}
  const channel=(rgb,k)=>parseInt(rgb.slice(k,k+2),16);
  function once(base,shares){
    return '#'+[1,3,5].map(k=>{
      const sum=shares.reduce((v,w,i)=>v+w*linear(channel(base[i].rgb,k)),0);
      return encode(sum/4).toString(16).padStart(2,'0').toUpperCase();
    }).join('');
  }
  function extend(state){
    if(!state.slots.length)return {...state,slots:[]};
    if(state.slots.length!==89)throw RangeError('Expected 89 positions');
    const inputs=palette(state),routes=[];
    for(let i=0;i<inputs.length;i++)for(let j=i;j<inputs.length;j++){
      const a=inputs[i],b=inputs[j],shares=[0,0,0,0];
      for(const part of [...a.parts,...b.parts])shares[part]++;
      const value=once(inputs,shares),staged=f.mix(a.rgb,b.rgb);
      const delta=[1,3,5].map(k=>channel(staged,k)-channel(value,k));
      routes.push({address:address(89+routes.length),group:'Mixing path',
        label:a.label+' + '+b.label,source:[a.address,b.address],shares,value,staged,delta});
    }
    return {...state,slots:state.slots.concat(routes)};
  }
  function analyze({slots}){
    if(slots.length!==144)throw RangeError('Expected 144 positions');
    const rows=slots.slice(89),groups=new Map();
    for(const r of rows){
      const key=r.shares.join(',');
      if(!groups.has(key))groups.set(key,[]);
      groups.get(key).push(r);
    }
    const classes=Array.from(groups.values());
    return {classes,summary:{paths:rows.length,compositions:classes.length,
      finalColors:new Set(rows.map(r=>r.value)).size,stagedColors:new Set(rows.map(r=>r.staged)).size,
      changed:rows.filter(r=>r.value!==r.staged).length,
      split:classes.filter(g=>new Set(g.map(r=>r.staged)).size>1).length,
      maxChannelChange:Math.max(...rows.flatMap(r=>r.delta.map(Math.abs)))}};
  }
  async function run(x,op,y,reports){return extend(await f.run(x,op,y,reports));}
  return Object.freeze({palette,extend,analyze,run});
})();
if(typeof module!=='undefined')module.exports=Fib144;
