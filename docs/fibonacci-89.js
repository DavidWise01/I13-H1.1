/* I-13 Factory · Chromatics. Visible mixtures, sign products and SU(3)
   examples are separate. No physical dynamics or force magnitudes. */
'use strict';
const Fib89=(()=>{
  const f=typeof module!=='undefined'?require('./fibonacci-55.js'):Fib55;
  const hex=i=>'0x'+i.toString(16).padStart(2,'0').toUpperCase();
  function pairs(n){
    const result=[];
    for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)result.push([i,j]);
    return result;
  }
  function mix(left,right){
    // Equal intensity in linear light, then round back to 8-bit sRGB.
    if(![left,right].every(c=>typeof c==='string'&&/^#[0-9a-f]{6}$/i.test(c)))throw RangeError('Expected #RRGGBB');
    function linear(c){
      const t=parseInt(c,16)/255;
      return t<=0.04045?t/12.92:((t+0.055)/1.055)**2.4;
    }
    return '#'+[1,3,5].map(i=>{
      const t=(linear(left.slice(i,i+2))+linear(right.slice(i,i+2)))/2;
      const encoded=t<=0.0031308?12.92*t:1.055*t**(1/2.4)-0.055;
      return Math.round(encoded*255).toString(16).padStart(2,'0').toUpperCase();
    }).join('');
  }
  // Orthogonal determinant-one quarter turns, embedded in SU(3).
  // Use a canonical +0 so JSON and strict numeric readback agree.
  function turn(plane,sign,v){
    if(![1,-1].includes(sign)||!Array.isArray(v)||v.length!==3||!v.every(Number.isFinite))
      throw RangeError('Expected a sign and three finite components');
    const [x,y,z]=v;
    if(plane==='12')return [-sign*y||0,sign*x||0,z];
    if(plane==='23')return [x,-sign*z||0,sign*y||0];
    throw RangeError('Unknown plane');
  }
  function order(a,b,basis=1){
    if(![1,2,3].includes(basis))throw RangeError('Expected basis 1, 2 or 3');
    const start=[1,2,3].map(n=>Number(n===basis));
    const A=turn('12',a,start),B=turn('23',b,start);
    return {start,AB:[A,turn('23',b,A)],BA:[B,turn('12',a,B)]};
  }
  function extend(state){
    if(!state.slots.length)return {...state,slots:[]};
    if(state.slots.length!==55)throw RangeError('Expected a 55-position frame');
    const ops=Array.from({length:8},(_,i)=>f.read(state,i));
    const palette=pairs(4).map(([i,j],k)=>{
      const a=ops[2*i],b=ops[2*j];
      return {address:hex(83+k),group:'Blend',label:a.affinity+' × '+b.affinity,
        source:[a.universe,b.universe],value:mix(a.rgb,b.rgb)};
    });
    const interactions=pairs(8).map(([i,j],k)=>{
      const x=ops[i],y=ops[j],signs=[x,y].map(o=>o.aspect==='Light'?1:-1);
      const blend=palette.find(p=>p.source[0]===x.universe&&p.source[1]===y.universe);
      return {address:hex(55+k),group:'Pair',indices:[i,j],source:[x.semantic,y.semantic],
        label:x.name+' '+x.aspect+' × '+y.name+' '+y.aspect,signs,
        value:signs[0]*signs[1],blend:blend?.address??null,rgb:blend?.value??x.rgb};
    });
    return {...state,slots:state.slots.concat(interactions,palette)};
  }
  function select(state,i,j,basis=1){
    if(!state.slots.length)return {status:'HOLD',reason:state.reason};
    if(![i,j].every(x=>Number.isInteger(x)&&x>=0&&x<8)||i===j)throw RangeError('Choose distinct operators');
    if(state.slots.length!==89)throw RangeError('Expected 89 positions');
    const pair=state.slots.slice(55,83).find(p=>p.indices[0]===Math.min(i,j)&&p.indices[1]===Math.max(i,j));
    // Address always uses the stored order. A and B use the chosen order.
    const source={slots:state.slots.slice(0,55)},a=f.read(source,i),b=f.read(source,j);
    const signs=i<j?pair.signs.slice():pair.signs.slice().reverse();
    return {status:state.status,reason:state.reason,a,b,pair,signs,basis,
      electric:pair.value===1?'Repel':'Attract',paths:order(...signs,basis)};
  }
  async function run(x,op,y,reports){return extend(await f.run(x,op,y,reports));}
  return Object.freeze({mix,turn,order,extend,select,run});
})();
if(typeof module!=='undefined')module.exports=Fib89;
