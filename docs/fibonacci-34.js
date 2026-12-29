/* I-13 Factory · Semantics are a projection of the existing 21 positions. */
'use strict';
const Fib34 = (() => {
  const f = typeof module !== 'undefined' ? require('./fibonacci-21.js') : Fib21;
  const addr = n => '0x'+n.toString(16).toUpperCase().padStart(2,'0');
  const verbs = ['Difference','Sum','Product','Ratio','Quanta'];
  const words = ['subtract y from x','combine x and y','multiply x by y','divide x by y','pack x high and y low'];
  const fmt = n => n===null?'HOLD':String(n);
  function operations(frame,base) {
    return frame.rows.map(({op,raw,byte,reason},i)=>({
      address:addr(21+i),source:base[8+i].address,group:'Meaning',label:verbs[i],
      op,value:raw,byte,action:words[i],reason,
      text:frame.x+' '+op+' '+frame.y+' = '+(reason?'HOLD · '+reason:byte?byte+' · '+raw:fmt(raw))
    }));
  }
  // One identity bit per name, followed by the aspect bit. These coordinates
  // are defined here by construction, rather than estimated from a corpus.
  function vector(index) {
    if(!Number.isInteger(index)||index<0||index>7)throw RangeError('Expected an operator index 0–7');
    return [0,1,2,3].map(n=>Number(n===Math.floor(index/2))).concat(index%2);
  }
  // A → B applied to C. An offset can leave the eight-point vocabulary.
  function transfer(a,b,c) {
    const A=vector(a),B=vector(b),C=vector(c);
    const offset=B.map((n,i)=>n-A[i]);
    const target=C.map((n,i)=>n+offset[i]);
    const d=Array.from({length:8},(_,i)=>i).find(i=>vector(i).every((n,j)=>target[j]===n));
    return {a,b,c,d:d??null,offset,target};
  }
  const roles=[
    ['Link','Trace'],['Remember','Forget'],['Foreground','Switch'],['Sense','Reflect']
  ];
  function read(frame,op) {
    const base=f.view(frame,op);
    if(!base)return {status:'HOLD',reason:frame.reason,slots:[]};
    const five=operations(frame,base);
    const selected=five.find(s=>s.op===op),{x,y}=frame;
    const byte=five[4].byte, gap=x-y;
    const items=base.slice(13).map(({address,label,value},i)=>{
      const identity=Math.floor(i/2),side=i%2;
      const s={address:addr(26+i),source:address,group:'Reading',label,value,
        action:roles[identity][side],vector:vector(i),input:selected.address};
      if(selected.reason)return {...s,text:selected.reason,effect:null};
      // Eight simultaneous readings of one frame, without persistent side effects.
      const expr=x+' '+op+' '+y, mirrored='0x'+(16*y+x).toString(16).padStart(2,'0').toUpperCase();
      const [effect,text]=[
        [{from:selected.source,to:address},'Send '+expr+' from '+selected.source+' to '+address+'.'],
        [{from:address,to:selected.source},'Trace '+address+' back to '+selected.source+' and the inputs '+x+', '+y+'.'],
        [{retained:{x,op,y,byte}},'Keep '+expr+' together with its input order '+byte+'.'],
        [{retained:null},'Keep only the signed value. Drop the input order from this reading.'],
        [{foreground:'Light',background:'Shadow'},'Bring Light forward. Shadow stays available.'],
        [{foreground:'Shadow',background:'Light'},'Bring Shadow forward. Light stays available.'],
        [{order:byte,delta:gap},'Read '+byte+' in input order. The difference is '+gap+'.'],
        [{order:mirrored,delta:y-x},'Read '+mirrored+' in reverse order. The difference is '+(y-x)+'.']
      ][i];
      return {...s,effect,text};
    });
    return {status:selected.reason?'HOLD':'READY',reason:selected.reason,root:frame.root,x,y,op,
      slots:base.concat(five,items)};
  }
  function analogy(state,a,b,c) {
    if(state.slots.length!==34)return {status:'HOLD',reason:state.reason};
    const relation=transfer(a,b,c);
    const terms=[a,b,c,relation.d].map(i=>i===null?null:state.slots[26+i]);
    return {...relation,terms,status:relation.d===null?'UNMAPPED':state.status};
  }
  async function run(x,op,y,reports) {
    return read(await f.frame(x,y,reports),op);
  }
  return Object.freeze({vector,transfer,read,analogy,run});
})();
if(typeof module!=='undefined')module.exports=Fib34;
