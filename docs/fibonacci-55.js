/* I-13 Factory · One semantic galaxy, four somatic universes. */
'use strict';
const Fib55 = (() => {
  const f=typeof module!=='undefined'?require('./fibonacci-34.js'):Fib34;
  const hex=n=>'0x'+n.toString(16).toUpperCase().padStart(2,'0');
  // Keep the original operator order and the original semantic vectors.
  const universes=Object.freeze([
    ['Jane','Orange','#FF994C','AI'],
    ['Icarium','Gray','#B7C0CB','Time'],
    ['Patricia','Purple','#BC91FF','Chaos'],
    ['TOPH','Green','#77DEA2','Root']
  ].map(([name,color,rgb,affinity],i)=>Object.freeze({name,color,rgb,affinity,address:hex(35+i)})));
  function extend(state){
    if(!state.slots.length)return {...state,slots:[]};
    if(state.slots.length!==34)throw RangeError('Expected 34 positions');
    const galaxy={address:hex(34),group:'Galaxy',label:'Semantics',value:universes.map(u=>u.address)};
    const worlds=universes.map((u,i)=>({address:u.address,group:'Universe',label:u.name,
      source:galaxy.address,value:[hex(26+2*i),hex(27+2*i)]}));
    function attributes(group,start){
      return state.slots.slice(26).map((s,i)=>{
        const u=universes[Math.floor(i/2)];
        if(s.label!==u.name+(i%2?' Shadow':' Light'))throw RangeError('Operator order mismatch');
        const entry={address:hex(start+i),group,label:s.label,source:s.address,universe:u.address};
        return group==='Color'?{...entry,value:u.color,rgb:u.rgb}:{...entry,value:u.affinity};
      });
    }
    return {...state,slots:state.slots.concat(galaxy,worlds,attributes('Color',39),attributes('Affinity',47))};
  }
  function read(state,i){
    if(!state.slots.length)return null;
    if(!Number.isInteger(i)||i<0||i>7||state.slots.length!==55)throw RangeError('Unknown reading');
    const s=state.slots[26+i],u=state.slots[35+Math.floor(i/2)];
    const color=state.slots[39+i],affinity=state.slots[47+i];
    return {index:i,name:u.label,universe:u.address,aspect:i%2?'Shadow':'Light',semantic:s.address,
      action:s.action,text:s.text,value:s.value,color:color.value,rgb:color.rgb,affinity:affinity.value,
      colorAddress:color.address,affinityAddress:affinity.address};
  }
  function transform(state,a,b,c){
    if(!state.slots.length)return {status:'HOLD',reason:state.reason};
    const t=f.transfer(a,b,c);
    return {...t,status:t.d===null?'UNMAPPED':state.status,
      from:read(state,c),to:t.d===null?null:read(state,t.d)};
  }
  async function run(x,op,y,reports){return extend(await f.run(x,op,y,reports));}
  return Object.freeze({universes,extend,read,transform,run});
})();
if(typeof module!=='undefined')module.exports=Fib55;
