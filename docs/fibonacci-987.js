/* I-13 · Patricia. Enumerate the three local ratios independently.
   Each observation identifies a set of sequences, even when several
   schedules or rounding rules for the same sequence fit. */
'use strict';
const Fib987=(()=>{
  const prev=typeof module!=='undefined'?require('./fibonacci-610.js'):Fib610;
  const modes=Object.freeze(['known','bit','hidden']);
  const ratios=Object.freeze(['5:8','1:1','8:5']);
  const weights=[[5,8],[1,1],[8,5]];
  const address=i=>'0x'+i.toString(16).toUpperCase();
  const valid=(x,msg)=>{if(!x)throw RangeError(msg);};
  const rgb=x=>typeof x==='string'&&/^#[0-9A-F]{6}$/.test(x);
  const linear=color=>[1,3,5].map(i=>{
    const x=parseInt(color.slice(i,i+2),16)/255;
    return x<=.04045?x/12.92:((x+.055)/1.055)**2.4;
  });
  const encode=triple=>'#'+triple.map(x=>Math.round(255*(x<=.0031308?12.92*x:1.055*x**(1/2.4)-.055))
    .toString(16).padStart(2,'0')).join('').toUpperCase();
  function mix(a,b,index){
    const [p,q]=weights[index];
    return a.map((x,i)=>(p*x+q*b[i])/(p+q));
  }
  function render(colors,recipe){
    valid(Array.isArray(colors)&&colors.length===4&&colors.every(rgb),'Expected four uppercase RGB values');
    valid(Number.isInteger(recipe)&&recipe>=0&&recipe<27,'Unknown recipe');
    const [x,y,z,w]=colors.map(linear);
    const a=mix(x,y,Math.floor(recipe/9)),b=mix(z,w,Math.floor(recipe/3)%3),end=recipe%3;
    const aMix=encode(a),bMix=encode(b);
    return {aMix,bMix,final:encode(mix(a,b,end)),staged:encode(mix(linear(aMix),linear(bMix),end))};
  }
  const clue=(recipe,mode)=>mode==='known'?recipe:mode==='bit'?Number(recipe%3===2):null;
  const key=(info,readings)=>[info,...readings].join('/');
  function build(s){
    valid(s.slots.length===610,'Expected 610 positions');
    const base=prev.roots(s),origins=new Map(base.map(r=>[r.address,r]));
    const sequences=prev.expand(s).map((row,i)=>{
      const colors=row.leaves.map(a=>origins.get(a)?.rgb);
      const control=render(colors,13);
      valid(row.aFirst===colors[0]&&row.bFirst===colors[2]&&control.aMix===row.aMix&&
        control.final===row.final&&control.staged===row.staged,'Inconsistent 610 control');
      return {address:address(610+i),group:'Sequence',source:row.branches.slice(),
        leaves:row.leaves.slice(),value:colors};
    });
    valid(sequences.length===256&&new Set(sequences.map(q=>q.leaves.join())).size===256,'Incomplete histories');
    const recipes=Array.from({length:27},(_,i)=>({
      address:address(866+i),group:'Recipe',value:[Math.floor(i/9),Math.floor(i/3)%3,i%3].map(j=>ratios[j]),
      heavyA:clue(i,'bit')
    }));
    const samples=recipes.map((_,r)=>sequences.map(({value:c})=>{
      const t=render(c,r);
      return [t.final,t.staged].map(last=>[last,t.aMix,c[0],c[2]]);
    }));
    return {sequences,recipes,samples};
  }
  function index(samples,mode,n){
    const buckets=new Map();
    const cases=samples.map((rows,r)=>rows.map((variants,i)=>variants.map(v=>{
      const k=key(clue(r,mode),v.slice(0,n));
      if(!buckets.has(k))buckets.set(k,new Set());
      const bucket=buckets.get(k);
      bucket.add(i);
      return bucket;
    })));
    return {buckets,cases};
  }
  const cache=new WeakMap();
  function extend(s){
    if(!s.slots.length)return {...s,slots:[]};
    const {sequences,recipes,samples}=build(s);
    const tests=[],totals=[],ties=[];
    for(const mode of modes){
      const perRecipe=recipes.map(r=>({group:'Recovery',source:r.address,mode,value:[]}));
      for(let n=1;n<=4;n++){
        const {buckets,cases}=index(samples,mode,n);
        const uncertain=new Set();
        let unique=0,worst=0;
        for(const [r,rows] of cases.entries()){
          const sizes=rows.map(([a,b],i)=>{
            const size=Math.max(a.size,b.size);
            if(size>1)uncertain.add(i);
            return size;
          });
          const result={readings:n,unique:sizes.filter(x=>x===1).length,worst:Math.max(...sizes)};
          perRecipe[r].value.push(result);
          unique+=result.unique;
          worst=Math.max(worst,result.worst);
        }
        totals.push({group:'Census',mode,readings:n,value:{unique,worst,guaranteed:256-uncertain.size}});
        if(n===4&&mode==='hidden')for(const [k,set] of buckets)if(set.size>1)
          ties.push({readings:k.split('/').slice(1),sequences:[...set].map(i=>sequences[i].address)});
      }
      tests.push(...perRecipe);
    }
    const extra=tests.concat(totals,{group:'Summary',label:'Patricia',value:{cases:6912,renderings:13824,ties}});
    extra.forEach((r,i)=>r.address=address(893+i));
    const out={...s,slots:s.slots.concat(sequences,recipes,extra)};
    cache.set(out,samples);
    return out;
  }
  function data(s){
    valid(s.slots.length===987,'Expected 987 positions');
    if(!cache.has(s))cache.set(s,build({slots:s.slots.slice(0,610)}).samples);
    return cache.get(s);
  }
  function observe(s,i,r,n,mode,method='final'){
    valid(Number.isInteger(i)&&i>=0&&i<256&&Number.isInteger(r)&&r>=0&&r<27,'Invalid case');
    valid(Number.isInteger(n)&&n>=1&&n<=4&&modes.includes(mode)&&['final','staged'].includes(method),'Invalid observation');
    return {mode,info:clue(r,mode),readings:data(s)[r][i][Number(method==='staged')].slice(0,n)};
  }
  function lookup(s,{mode,info,readings}){
    valid(modes.includes(mode)&&Number.isInteger(info===null?0:info)&&
      (mode==='known'?info!==null&&info>=0&&info<27:mode==='bit'?[0,1].includes(info):info===null),'Invalid weight information');
    valid(Array.isArray(readings)&&readings.length>=1&&readings.length<=4&&readings.every(rgb),'Invalid readings');
    const matches=new Map();
    for(const [r,rows] of data(s).entries()){
      if(clue(r,mode)!==info)continue;
      for(const [i,variants] of rows.entries()){
        if(variants.some(v=>readings.every((x,j)=>x===v[j]))){
          if(!matches.has(i))matches.set(i,{sequence:i,recipes:[]});
          matches.get(i).recipes.push(r);
        }
      }
    }
    return [...matches.values()];
  }
  async function run(x,op,y,reports){return extend(await prev.run(x,op,y,reports));}
  return Object.freeze({modes,ratios,render,extend,run,observe,lookup});
})();
if(typeof module!=='undefined')module.exports=Fib987;
