// MAZE-FEL-3 finite controls; candidate search intentionally exhaustive on tiny inputs.
const result = (function checkCompletion(){
 let seed=0xb72c8e31, checks=0, cases=0, sat=0, unsat=0, prefixFailures=0, repeatedClauseFailures=0, maxAttempts=0;
 const rand=n=>{seed=(Math.imul(seed,1103515245)+12345)>>>0;return (seed>>>8)%n;};
 const assert=(v,m)=>{checks++;if(!v)throw Error(m);};
 function run(B,C){
  const n=B.length,L=B.flat(2).length;
  function trace(x){
   const first=new Map(),state=new Map(),observed=[];
   for(let i=0;i<n;i++)for(const d of B[i][(x>>i)&1]){
    observed.push([d.id,d.g]);
    if(state.has(d.g)&&state.get(d.g)===0)return {observed,closed:[first.get(d.g)],prefix:true};
    if(!state.has(d.g)){state.set(d.g,d.sign);first.set(d.g,d.id);}
   }
   for(const c of C)for(const g of c)assert(state.has(g),"promise: uncommitted group");
   for(const c of C)if(c.every(g=>state.get(g)===0))return {observed,closed:c.map(g=>first.get(g)),clause:c};
   return {observed,closed:[],success:true};
  }
  const traces=Array.from({length:1<<n},(_,x)=>trace(x));
  const actual=traces.some(t=>t.success);
  const labels=new Map(),zero=new Set(),known=new Map();
  function candidate(x){
   const ids=B.flatMap((branches,i)=>branches[(x>>i)&1].map(d=>d.id)); // IDs and lengths only; no hidden label/sign access.
   const universe=[...new Set([...labels.values(),...[...known.values()].flat()])];
   for(let i=1;i<=L;i++)universe.push(-i); // fresh placeholders, actual labels nonnegative.
   function dfs(i,state){
    if(i===ids.length)return [...known.values()].every(c=>c.some(g=>state.get(g)===1));
    const id=ids[i],ls=labels.has(id)?[labels.get(id)]:universe;
    for(const g of ls){
     if(state.has(g)){if(state.get(g)===1&&dfs(i+1,state))return true;}
     else for(const s of zero.has(id)?[0]:[1,0]){
      state.set(g,s);const ok=dfs(i+1,state);state.delete(g);if(ok)return true;
     }
    }
    return false;
   }
   return dfs(0,new Map());
  }
  let attempts=0,answer;
  for(;;){
   let x=-1;
   for(let y=0;y<1<<n;y++){
    const ok=candidate(y);if(traces[y].success)assert(ok,"real success lost");if(ok&&x<0)x=y;
   }
   if(x<0){answer=false;break;}
   const t=trace(x);attempts++;
   if(t.success){answer=true;break;}
   const before=labels.size+zero.size+known.size;
   for(const [id,g] of t.observed){assert(!labels.has(id)||labels.get(id)===g,"label mismatch");labels.set(id,g);}
   for(const id of t.closed)zero.add(id);
   if(t.prefix)prefixFailures++;
   if(t.clause){const k=JSON.stringify(t.clause);if(known.has(k))repeatedClauseFailures++;known.set(k,t.clause);}
   assert(labels.size+zero.size+known.size>before,"no progress");
   assert(attempts<=2*L+C.length,"failure cap");
  }
  assert(answer===actual,"wrong decision");assert(attempts<=2*L+C.length+1,"total cap");
  cases++;if(answer)sat++;else unsat++;maxAttempts=Math.max(maxAttempts,attempts);
 }
 // Explicit case: blocked controls and alternative first event; one clause, all legal paths commit group 0.
 run([[[{id:0,g:0,sign:0}],[{id:1,g:0,sign:1}]],[[{id:2,g:0,sign:1}],[{id:3,g:0,sign:1}]]],[[0]]);
 for(let t=0;t<750;t++){
  const n=2+rand(2);let id=0;
  const B=Array.from({length:n},()=>Array.from({length:2},()=>[{id:id++,g:rand(3),sign:rand(2)}]));
  let common=new Set([0,1,2]);
  for(let x=0;x<1<<n;x++){
   const state=new Map();let ok=true;
   for(let i=0;i<n;i++){const d=B[i][(x>>i)&1][0];if(state.get(d.g)===0){ok=false;break;}if(!state.has(d.g))state.set(d.g,d.sign);}
   if(ok)common=new Set([...common].filter(g=>state.has(g)));
  }
  if(!common.size)continue;
  const gs=[...common],C=Array.from({length:1+rand(5)},()=>Array.from({length:1+rand(3)},()=>gs[rand(gs.length)]));
  run(B,C);
 }
 return {cases,sat,unsat,checks,prefixFailures,repeatedClauseFailures,maxAttempts};
})();
console.log(JSON.stringify(result));
