/* A 21-position view of the existing I-13 experiment. No new VM opcodes. */
'use strict';
const Fib21 = (() => {
  const m = typeof module !== 'undefined' ? require('./fibonacci-13.js') : Fib13;
  const root = '73b4b427308270c76121c5ba28e59e920e15f6385fb00dc0e2da2fc68c5e37a2';
  const hex = i => '0x'+i.toString(16).toUpperCase().padStart(2,'0');
  const labels = ['Seed x','Seed y','Witness A','Witness B','Pair leaf','A leaf','B leaf','Root',
    ...m.operants,...m.operators.map(o=>o.name+' '+o.aspect)];
  const layout = Object.freeze(labels.map((label,i)=>Object.freeze({
    address:hex(i),label,group:i<8?'Origin':i<13?'Operant':'Operator'
  })));
  async function frame(x,y,reports=['A','B'].map(m.witness)) {
    const pair=m.seed();
    // Snapshot external reports before any async work. Every cell uses the same seed.
    const copy=structuredClone(reports);
    const genesis=await m.lock(pair,copy);
    if (genesis.root!==root) return {status:'HOLD',reason:genesis.reason||'Unexpected root',root:null,rows:[]};
    const rows=await Promise.all(m.operants.map(async op=>{
      const runs=await Promise.all(m.operators.map((_,i)=>m.run(pair,copy,x,op,y,i)));
      if(runs.some(run=>run.genesis.root!==root)) throw Error('Inconsistent seed');
      const results=runs.map(run=>run.result);
      const first=results[0];
      return {op,raw:first.raw??null,byte:first.byte??null,reason:first.reason??null,
        values:results.map(r=>r.value??null)};
    }));
    return {status:'LOCKED',root,x,y,genesis,rows};
  }
  function view(state,op) {
    if(state.status!=='LOCKED')return null;
    const row=state.rows.find(r=>r.op===op);
    if(!row)throw RangeError('Unknown operant');
    const g=state.genesis;
    const values=[1,1,g.records[1][2],g.records[2][2],...g.leaves,g.root,
      ...state.rows.map(r=>r.raw),...row.values];
    return layout.map((slot,i)=>({...slot,value:values[i]}));
  }
  return Object.freeze({frame,view,layout,root});
})();
if (typeof module !== 'undefined') module.exports=Fib21;
