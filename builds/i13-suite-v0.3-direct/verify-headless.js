// v0+1 2026-12-01 - repo-local verifier: needs only the .html. Emits the VM, checks lineage,
// runs the 8-program lab headless, and feeds 3 known-bad programs + 1 tampered byte that MUST make noise.
// usage: node verify-headless.js i13-suite-v0.3-direct-wasm.html
'use strict';
const fs=require('fs');
const html=fs.readFileSync(process.argv[2],'utf8');
const js=html.slice(html.indexOf('<script>')+8,html.indexOf('const $=id=>'));   // engine only, no DOM
const harness=`
let W=null,identityCache=new Map();
function stable(v){if(v===null||typeof v!=="object")return JSON.stringify(v);if(Array.isArray(v))return "["+v.map(stable).join(",")+"]";const ks=Object.keys(v).sort();return "{"+ks.map(k=>JSON.stringify(k)+":"+stable(v[k])).join(",")+"}"}
return (async()=>{
 const bytes=I13DirectWasm.emit(); const lin=await I13DirectWasm.verify(bytes);
 W=(await WebAssembly.instantiate(bytes,{})).instance.exports;
 const run=async src=>{const h=await IReader.read(src);const c=I13WasmVM3.compile(h.ast);const v=I13WasmVM3.validate(W,c);return {v,r:v.ok?I13WasmVM3.execute(W,c):null}};
 const out=[];for(const [n,s,e] of TESTS){try{const x=await run(s);const ok=x.v.ok&&x.r&&x.r.ok&&Object.entries(e).every(([k,val])=>x.r.globals[k]===val);out.push([n,ok,JSON.stringify(x.r&&x.r.globals)])}catch(err){out.push([n,false,err.message])}}
 // known-bad: each must make noise
 const bad=[["div by zero","I x <- 1/0\\n"],["undeclared assign","y <- 3\\n"],["runaway recursion","def f(I n){ -> f(n+1) }\\nI z <- f(0)\\n"]];
 const kb=[];for(const [n,s] of bad){let noise;try{const x=await run(s);noise=!(x.v.ok&&x.r&&x.r.ok)?(x.r?x.r.error:x.v.error):null}catch(err){noise=err.message}kb.push([n,noise])}
 const tampered=bytes.slice();tampered[200]^=1;const lt=await I13DirectWasm.verify(tampered);
 const sample=await run(SAMPLE);
 return {lin,exports:WebAssembly.Module.exports(new WebAssembly.Module(bytes)).length,imports:WebAssembly.Module.imports(new WebAssembly.Module(bytes)).length,out,kb,tamper_sha_match:lt.sha256_match,sample:sample.r&&sample.r.globals,producers:Buffer.from(I13DirectWasm.SECTIONS[9][1],'hex').toString('latin1').replace(/[^ -~]/g,'.')};
})();`;

new Function(js+harness)().then(r=>console.log(JSON.stringify(r,null,1))).catch(e=>{console.error('HARNESS FAIL',e);process.exit(1)});
