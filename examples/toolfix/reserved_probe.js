const {chromium}=require('playwright');const fs=require('fs');
const RES=['top','name','status','parent','self','length','origin','location','history','event','screen','frames','closed','opener'];
(async()=>{const b=await chromium.launch();const out=[];
for(const kw of ['const','let','var','function']){for(const n of RES){const decl=kw==='function'?`function ${n}(){}`:`${kw} ${n}=1;`;
 fs.writeFileSync('/tmp/rp.html',`<html><body><script>${decl}</script></body></html>`);const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.goto('file:///tmp/rp.html');await p.waitForTimeout(50);await p.close();
 if(errs.length)out.push(`${kw} ${n}`)}}
console.log('THROWS = '+out.length);console.log(out.join('\n'));await b.close()})();
