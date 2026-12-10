const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const base='/home/claude/ext/mayhem/spheres';
const pages=[...fs.readdirSync(base+'/navier-stokes').map(f=>['ns',base+'/navier-stokes/'+f]),...fs.readdirSync(base+'/stokes').map(f=>['st',base+'/stokes/'+f]),
 ['ns-KB','/home/claude/work/audit/tam/navier-stokes/the-taylor-green-vortex.html'],['st-KB','/home/claude/work/audit/tam/stokes/stokes-drag.html']];
(async()=>{const b=await chromium.launch();const out=[];
 for(const [k,f] of pages){const p=await b.newPage({viewport:{width:1100,height:900}});const errs=[];p.on('pageerror',e=>errs.push(e.message.slice(0,140)));p.on('console',m=>{if(m.type()==='error')errs.push(('console: '+m.text()).slice(0,140))});
  try{await p.goto('file://'+f,{timeout:60000});await p.waitForTimeout(k.startsWith('ns')?9000:2500);}catch(e){errs.push('load: '+e.message.slice(0,100))}
  const r=await p.evaluate(()=>{const pr=document.getElementById('proof');const t=document.body.innerText;const lines=t.split('\n').filter(l=>/self-check|LIT on load|FAIL|failed|did not check/i.test(l)).slice(0,4);return {proof:pr?pr.innerText.slice(0,220):null,lines}}).catch(e=>({proof:'eval error '+e.message}));
  out.push({k,f:path.basename(f),errs,...r});await p.close();console.error(k,path.basename(f),errs.length?'ERR':'ok')}
 fs.writeFileSync('audit.json',JSON.stringify(out,null,1));await b.close()})();
