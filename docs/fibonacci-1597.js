/* Jane · exact finite decision tree. Only observations enter the policy.
   Every (sequence, recipe, rounding) row has the same probability. */
'use strict';
const Fib1597=(()=>{
  const prev=typeof module!=='undefined'?require('./fibonacci-987.js'):Fib987;
  const sensors=Object.freeze(['final','mix','firstA','firstB','bit']);
  const methods=['final','staged'];
  const cache=new WeakMap();
  const address=i=>'0x'+i.toString(16).toUpperCase();
  const check=(v,msg)=>{if(!v)throw RangeError(msg);};
  const permutations=a=>a.length?a.flatMap(q=>permutations(a.filter(x=>x!==q)).map(o=>[q,...o])):[[]];
  const orders=permutations([1,2,3,4]);
  function engine(s){
    check([987,1597].includes(s.slots.length),'Expected 987 or 1597 positions');
    if(cache.has(s))return cache.get(s);
    const base=s.slots.length===987?s:{slots:s.slots.slice(0,987)};
    const rows=[];
    for(let i=0;i<256;i++)for(let r=0;r<27;r++){
      const t=prev.render(base.slots[610+i].value,r);
      for(const method of methods){
        const o=prev.observe(base,i,r,4,'bit',method);
        const v=[...o.readings,o.info];
        check(v[0]===t[method]&&v[1]===t.aMix&&v[2]===base.slots[610+i].value[0]&&
          v[3]===base.slots[610+i].value[2]&&v[4]===base.slots[866+r].heavyA,'Inconsistent source');
        rows.push({i,v});
      }
    }
    function split(group,q){
      const out=new Map();
      for(const row of group){
        const v=row.v[q];
        if(!out.has(v))out.set(v,[]);
        out.get(v).push(row);
      }
      return out;
    }
    const memo=new Map();
    // For uniform rows, the total cost of a question is group size plus
    // the optimal totals of its answer groups. Tie order follows sensors.
    function solve(group,seen){
      const key=seen.join('/');
      if(memo.has(key))return memo.get(key);
      const ids=[...new Set(group.map(x=>x.i))];
      const node={ids,size:group.length,cost:0,options:[],next:null};
      if(ids.length>1){
        for(let q=1;q<=4;q++){
          if(seen[q]!=null)continue;
          let cost=group.length;
          const parts=split(group,q);
          for(const [value,subset] of parts){
            const after=seen.slice();after[q]=value;
            cost+=solve(subset,after).cost;
          }
          node.options.push({sensor:sensors[q],cost,outcomes:parts.size});
          if(node.next===null||cost<node.cost){node.cost=cost;node.next=q;}
        }
        check(node.next!==null,'Unresolved full reading');
      }
      memo.set(key,node);
      return node;
    }
    const initial=split(rows,0);
    for(const [value,group] of initial)solve(group,[value,null,null,null,null]);
    const model={rows,initial,memo,solve};
    cache.set(s,model);
    return model;
  }
  // An observation can be supplied by a caller, independent of the simulator.
  function next(s,observed){
    check(observed&&Object.hasOwn(observed,'final')&&Object.keys(observed).every(k=>sensors.includes(k)),'Expected final and known sensors');
    const seen=sensors.map((k,j)=>{
      if(!Object.hasOwn(observed,k))return null;
      const v=observed[k];
      check(j===4?[0,1].includes(v):typeof v==='string'&&/^#[0-9A-F]{6}$/.test(v),'Invalid reading');
      return v;
    });
    const model=engine(s);
    let node=model.memo.get(seen.join('/'));
    if(!node){
      const group=(model.initial.get(seen[0])||[]).filter(x=>seen.every((v,j)=>v===null||v===x.v[j]));
      node=model.solve(group,seen);
    }
    return {status:node.size===0?'NONE':node.ids.length===1?'UNIQUE':'ASK',
      sequences:node.ids.slice(),count:node.size,ask:sensors[node.next]??null,
      options:node.options.map(x=>({...x}))};
  }
  function sample(s,i,r,method){
    check(Number.isInteger(i)&&i>=0&&i<256&&Number.isInteger(r)&&r>=0&&r<27&&methods.includes(method),'Invalid case');
    const row=engine(s).rows[54*i+2*r+methods.indexOf(method)];
    return Object.fromEntries(sensors.map((name,q)=>[name,row.v[q]]));
  }
  function extend(s){
    if(!s.slots.length)return {...s,slots:[]};
    check(s.slots.length===987,'Expected 987 positions');
    const model=engine(s);
    const names=['jane','fixed','original'];
    const blank=()=>({jane:0,fixed:0,original:0});
    const seq=Array.from({length:512},(_,j)=>({group:'Sequence cost',source:address(610+Math.floor(j/2)),method:methods[j%2],value:blank()}));
    const recipes=Array.from({length:27},(_,j)=>({group:'Recipe cost',source:address(866+j),value:blank()}));
    const masks=Array.from({length:16},(_,m)=>({group:'Jane visits',read:sensors.filter((k,q)=>q===0||m&(1<<(q-1))),
      value:{stop:0,mix:0,firstA:0,firstB:0,bit:0}}));
    const hist=names.flatMap(policy=>methods.flatMap(method=>Array.from({length:5},(_,k)=>({
      group:'Read count',policy,method,reads:k+1,value:0
    }))));
    const fixed=orders.map(order=>({group:'Fixed order',order:order.map(q=>sensors[q]),value:{total:0,worst:0}}));
    const total=blank(),worst=blank();
    // Evaluate using each rendered row, stopping at a single root order.
    function walk(row,order){
      const seen=[row.v[0],null,null,null,null];
      let m=0;
      for(let k=0;k<=4;k++){
        const node=model.memo.get(seen.join('/'));
        const q=order?order[k]:node.next;
        if(!order)masks[m].value[node.ids.length===1?'stop':sensors[q]]++;
        if(node.ids.length===1){
          check(node.ids[0]===row.i,'Incorrect sequence');
          return k+1;
        }
        seen[q]=row.v[q];m|=1<<(q-1);
      }
      throw Error('No decision');
    }
    const costs=orders.map((order,j)=>model.rows.map(row=>{
      const reads=walk(row,order),v=fixed[j].value;
      v.total+=reads;v.worst=Math.max(v.worst,reads);
      return reads;
    }));
    const best=fixed.reduce((b,t,j)=>t.value.total<fixed[b].value.total?j:b,0);
    const comparisons={fewer:0,same:0,more:0};
    model.rows.forEach((row,j)=>{
      const counts=[walk(row,null),costs[best][j],costs[0][j]];
      comparisons[counts[0]<counts[1]?'fewer':counts[0]>counts[1]?'more':'same']++;
      names.forEach((name,p)=>{
        const n=counts[p];
        total[name]+=n;worst[name]=Math.max(worst[name],n);
        hist[p*10+(j%2)*5+n-1].value++;
        seq[2*row.i+j%2].value[name]+=n;
        recipes[Math.floor(j/2)%27].value[name]+=n;
      });
    });
    const summary={group:'Summary',label:'Jane',value:{cases:6912,renderings:model.rows.length,
      colors:model.initial.size,total,worst,comparisons,bestOrder:fixed[best].order.slice()}};
    const extra=seq.concat(recipes,fixed,masks,hist,summary);
    extra.forEach((x,j)=>x.address=address(987+j));
    const out={...s,slots:s.slots.concat(extra)};
    cache.set(out,model);
    return out;
  }
  async function run(x,op,y,reports){return extend(await prev.run(x,op,y,reports));}
  return Object.freeze({run,extend,next,sample,sensors});
})();
if(typeof module!=='undefined')module.exports=Fib1597;
