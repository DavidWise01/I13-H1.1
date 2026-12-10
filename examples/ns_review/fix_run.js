const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const res={};
 const go=async(k,f,act)=>{const p=await b.newPage({viewport:{width:1200,height:1000}});const errs=[];p.on('pageerror',e=>errs.push(e.message.slice(0,140)));
  await p.goto('file://'+f);await p.waitForTimeout(2500);const r=await p.evaluate(()=>{const pr=document.getElementById('proof');const lit=document.getElementById('litbadge');const au=document.getElementById('auditout');const fb=document.getElementById('failb');
   return {proof:pr?pr.innerText.slice(0,260):null,lit:lit?lit.innerText:null,audit:au?au.innerText.slice(0,160):null,fail:fb&&getComputedStyle(fb).display!=='none'?fb.innerText:null,verdict:(document.getElementById('verdict')||{}).innerText}});
  if(act){await p.click('#tamper');await p.waitForTimeout(500);r.after=await p.evaluate(()=>({audit:document.getElementById('auditout').innerText.slice(0,120),verdict:document.getElementById('verdict').innerText}))}
  // extreme slider setting that used to false-alarm: mu .15, G 3.4, H 1.4
  if(act){await p.click('#restore');await p.evaluate(()=>{const set=(id,v)=>{const e=document.getElementById(id);e.value=v;e.dispatchEvent(new Event('input'))};set('mu',0.15);set('G',3.4);set('H',1.4)});await p.waitForTimeout(300);r.worstSetting=await p.evaluate(()=>document.getElementById('verdict').innerText)}
  res[k]={errs,...r};await p.close()};
 await go('pipe_patched','/home/claude/ext/ud0/world2/the-navier-stokes.html',true);
 await go('pipe_original','/tmp/ns_orig.html',true);
 await go('millikan_patched','/home/claude/ext/mayhem/spheres/stokes/millikan-oil-drop.html',false);
 await go('millikan_KB','/home/claude/work/audit/tam2/millikan-oil-drop.html',false);
 console.log(JSON.stringify(res,null,1));await b.close()})();
