/* I-13 · Fibonacci experiment. Browser and Node 22+ reference model. */
'use strict';
const Fib13 = (() => {
  const notation = '{{ 1 1 2 3 [[ 5 (( 8 )) ]] }}';
  const names = Object.freeze(['Jane', 'Icarium', 'Patricia', 'TOPH']);
  const operants = Object.freeze(['-', '+', '*', '/', '|']);
  const operators = Object.freeze(names.flatMap(name => [1,-1].map(sign =>
    Object.freeze({name, sign, aspect:sign===1?'Light':'Shadow'}))));
  const seed = () => [['0x00',1],['0x01',1]];
  const witness = id => ({id, pair:seed()});
  const encoder = new TextEncoder();
  const digest = async (tag, ...parts) => new Uint8Array(await crypto.subtle.digest(
    'SHA-256', Uint8Array.of(tag, ...parts.flatMap(p => Array.from(p)))));
  const hex = bytes => Array.from(bytes,b=>b.toString(16).padStart(2,'0')).join('');
  const leaf = data => digest(0,encoder.encode(JSON.stringify(data)));
  const branch = (left,right) => digest(1,left,right);
  // Ordered binary tree with three leaves. The final leaf is never duplicated.
  async function lock(pair, reports) {
    const hold = reason => ({status:'HOLD',reason,root:null});
    if (JSON.stringify(pair)!==JSON.stringify(seed())) return hold('Seed mismatch');
    if (!Array.isArray(reports) || reports.length!==2 ||
        !['A','B'].every(id=>reports.some(w=>w?.id===id))) return hold('Need distinct A and B');
    const ordered = ['A','B'].map(id=>reports.find(w=>w.id===id));
    if (ordered.some(w=>JSON.stringify(w.pair)!==JSON.stringify(pair))) return hold('Witness disagreement');
    const records = [['I13/seed/v1',pair],...ordered.map(w=>['I13/witness/v1',w.id,w.pair])];
    const [s,a,b] = await Promise.all(records.map(leaf));
    const root = hex(await branch(await branch(s,a),b));
    return {status:'LOCKED', records, leaves:[s,a,b].map(hex),root};
  }
  function evaluate(x, op, y, index) {
    if (![x,y].every(v=>Number.isInteger(v)&&v>=0&&v<16)) throw RangeError('Expected two nibbles');
    if (!operants.includes(op) || !Number.isInteger(index) || !operators[index]) throw RangeError('Unknown selection');
    const operator = operators[index];
    if (op==='/' && !y) return {status:'HOLD',reason:'Division by zero'};
    const raw = op==='|' ? 16*x+y : op==='+' ? x+y : op==='-' ? x-y : op==='*' ? x*y : x/y;
    const value = raw===0 ? 0 : operator.sign*raw;
    // The polarity is separate from the packed byte, including for zero.
    return {status:'READY',x,op,y,operator,raw,value,
      byte:op==='|'?'0x'+raw.toString(16).toUpperCase().padStart(2,'0'):null};
  }
  async function run(pair,reports,x,op,y,index) {
    const genesis=await lock(pair,reports);
    if (genesis.status!=='LOCKED') return {genesis,result:null};
    return {genesis,result:evaluate(x,op,y,index)};
  }
  return Object.freeze({notation,names,operants,operators,seed,witness,lock,run});
})();
if (typeof module !== 'undefined') module.exports=Fib13;
