// Reproducible finite controls for MAZE-FEL-1/2.
const result = (function checker(){
 let seed=0x57b19a3d, checks=0, cases=0, sat=0, unsat=0, repeat=0, maxAttempts=0;
 const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;};
 const assert=(x,msg)=>{checks++;if(!x)throw Error(msg);};
 function run(branches,clauses){
  const n=branches.length,L=branches.flat(2).length;
  const visible=branches.map(stage=>stage.map(branch=>branch.map(d=>({id:d.id,g:d.g}))));
  const first=x=>{const m=new Map();for(let i=0;i<n;i++)for(const d of visible[i][(x>>i)&1])if(!m.has(d.g))m.set(d.g,d.id);return m;};
  function physical(x){
   const c=new Map();
   for(let i=0;i<n;i++)for(const d of branches[i][(x>>i)&1]){
    assert(!c.has(d.g)||c.get(d.g)===1,"control is closed");
    if(!c.has(d.g))c.set(d.g,d.sign);
   }
   for(const clause of clauses){
    for(const g of clause)assert(c.has(g),"uncommitted verification group");
    if(clause.every(g=>c.get(g)===0))return clause.slice();
   }
   return null;
  }
  const truth=Array.from({length:1<<n},(_,x)=>physical(x)===null);
  const actual=truth.some(Boolean);const bad=new Set(),known=new Map();let attempts=0, result;
  for(;;){
   const candidates=[];
   for(let x=0;x<1<<n;x++){
    const m=first(x);
    const ok=[...known.values()].every(C=>C.some(g=>!bad.has(m.get(g))));
    if(truth[x])assert(ok,"lost genuine witness");
    if(ok)candidates.push(x);
   }
   if(!candidates.length){result=false;break;}
   const x=candidates[0],m=first(x),failure=physical(x);attempts++;
   if(failure===null){result=true;break;}
   const key=JSON.stringify(failure),before=known.size+bad.size;
   if(known.has(key))repeat++;
   known.set(key,failure);
   for(const g of failure){assert(m.has(g),"no first event");bad.add(m.get(g));}
   assert(known.size+bad.size>before,"no progress");
   assert(attempts<=clauses.length+L,"too many failures");
  }
  assert(result===actual,"wrong decision");
  assert(attempts<=clauses.length+L+1,"attempt cap");
  cases++;if(result)sat++;else unsat++;maxAttempts=Math.max(maxAttempts,attempts);
 }
 // Two distinct negative first events for the same observed clause force a repeat.
 run([[[{id:0,g:0,sign:0}],[{id:1,g:0,sign:0}]]],[[0]]);
 // Overlapping group controls; later optional minus never occurs after a prior minus.
 for(let t=0;t<1200;t++){
  const n=3+rand(5);let id=0;
  const B=Array.from({length:n},(_,i)=>Array.from({length:2},()=> {
   const d=[{id:id++,g:i,sign:rand(2)}];
   for(let j=i+1;j<n;j++)if(rand(3)===0)d.push({id:id++,g:j,sign:1});
   return d;
  }));
  const q=1+rand(3*n+2),C=Array.from({length:q},()=>Array.from({length:1+rand(3)},()=>rand(n)));
  run(B,C);
 }
 // Original complementary-group CNF family with fixed width three.
 for(let t=0;t<600;t++){
  const n=3+rand(5);let id=0;
  const B=Array.from({length:n},(_,i)=>Array.from({length:2},(_,a)=>[
   {id:id++,g:2*i,sign:a},{id:id++,g:2*i+1,sign:1-a}]));
  const q=1+rand(8*n),C=Array.from({length:q},()=>{
   const vs=[];while(vs.length<3){const v=rand(n);if(!vs.includes(v))vs.push(v);}
   return vs.map(v=>2*v+rand(2));
  });
  run(B,C);
 }
 return {cases,sat,unsat,checks,repeat,maxAttempts};
})();
console.log(JSON.stringify(result));
