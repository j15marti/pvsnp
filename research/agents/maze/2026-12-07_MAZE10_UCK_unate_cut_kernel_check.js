function check(){
 let checks=0,forms=0,assignments=0,graphs=0;
 const assert=(x)=>{checks++;if(!x)throw Error("failed "+checks)};
 const pop=x=>{let c=0;for(;x;x&=x-1)c++;return c};
 const clauses=[ [1],[-1],[2],[-2],[1,2],[1,-2],[-1,2],[-1,-2] ];
 function makeGraph(termsBySection){
  const V=[];const node=(kind="normal")=>(V.push({kind,e:[]}),V.length-1);
  const edge=(a,b,l=-1)=>V[a].e.push([b,l]);
  const fail=()=>node("fail");
  let start=node(),s=start;
  for(const terms of termsBySection){
   const ends=[];let cur=s;
   for(let j=0;j<terms.length;j++){
    const next=j+1<terms.length?node():fail();
    let dest=node();edge(cur,dest,terms[j][0]);edge(cur,next);
    for(let k=1;k<terms[j].length;k++){const d=node();edge(dest,d,terms[j][k]);edge(dest,fail());dest=d}
    ends.push(dest);cur=next;
   }
   let acc=ends[0];for(let j=1;j<ends.length;j++){const merge=node();edge(acc,merge);edge(ends[j],merge);acc=merge}
   const next=node();edge(acc,next);s=next;
  }
  V[s].kind="exit";
  const indeg=V.map(()=>0);for(const v of V)for(const [j] of v.e)indeg[j]++;
  for(let i=0;i<V.length;i++){const v=V[i];assert(indeg[i]+v.e.length<=3);if(v.e.length===2){assert(v.e.filter(e=>e[1]===-1).length===1);assert(indeg[i]===1||i===start)}if(v.kind==="normal")assert(v.e.some(e=>e[1]===-1))}
  const order=[],queue=indeg.map((d,i)=>d===0?i:-1).filter(i=>i>=0);
  while(queue.length){const i=queue.pop();order.push(i);for(const [j] of V[i].e)if(--indeg[j]===0)queue.push(j)}
  assert(order.length===V.length);graphs++;
  return {V,start,order};
 }
 function values(g,x){const r=g.V.map(()=>false);for(const i of g.order.slice().reverse()){const v=g.V[i];r[i]=v.kind==="exit"||v.e.some(([j,l])=>(l<0||((x>>l)&1))&&r[j])}return r}
 function minset(a,k){const z=[...new Set(a)].filter(x=>pop(x)<=k).sort((a,b)=>pop(a)-pop(b)||a-b),r=[];for(const x of z)if(!r.some(y=>(x&y)===y))r.push(x);return r}
 function cuts(g,k){const r=g.V.map(()=>[]);for(const i of g.order.slice().reverse()){const v=g.V[i];if(v.kind==="exit"){r[i]=[];continue}let cur=[0];for(const [j,l] of v.e){const c=minset([...r[j],...(l<0?[]:[1<<l])],k);cur=minset(cur.flatMap(a=>c.map(b=>a|b)),k)}r[i]=cur}return r}
 for(let mask=0;mask<256;mask++){
  const F=clauses.filter((_,i)=>(mask>>i)&1);
  const n=2,m=7,all=(1<<m)-1;
  const B=Array.from({length:n},(_,i)=>[[2*i],[2*i+1]]);
  const E=[...Array.from({length:n},(_,i)=>[2*i,2*i+1]),...F.map(c=>c.map(l=>2*(Math.abs(l)-1)+(l>0?1:0))),[4],[5],[6]];
  const g=makeGraph([...B,E]),K=cuts(g,2),actual=Array.from({length:1<<m},(_,x)=>values(g,x)[g.start]);
  const sat=Array.from({length:4},(_,x)=>F.every(c=>c.some(l=>Boolean((x>>(Math.abs(l)-1))&1)===(l>0)))).some(Boolean);
  let equal=true;
  for(let x=0;x<=all;x++){
   const base=(x&3)!==0&&(x&12)!==0;
   const ev=E.some(term=>term.every(l=>((x>>l)&1)===1));
   assert(actual[x]===(base&&ev));const approx=K[g.start].every(c=>(x&c)!==0);assert(approx===base);if(approx!==actual[x])equal=false;assignments++;
  }
  assert(equal===!sat);
  for(let S=0;S<=all;S++)if(pop(S)<=2){assert((!actual[all^S])===K[g.start].some(c=>(c&S)===c))}
  forms++;
 }
 // Independent random positive DAGs: compare truncated cut DP to direct vertex-wise deletion tests.
 let seed=1234567;const rnd=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n);
 for(let z=0;z<500;z++){
  const V=Array.from({length:12},(_,i)=>({kind:i===11?"exit":i===10?"fail":"normal",e:[]}));
  for(let i=0;i<10;i++){V[i].e.push([i+1+rnd(11-i),-1]);if(rnd(2))V[i].e.push([i+1+rnd(11-i),rnd(5)])}
  const g={V,start:0,order:V.map((_,i)=>i)},K=cuts(g,2),all=31;
  for(let S=0;S<=all;S++)if(pop(S)<=2){const R=values(g,all^S);for(let i=0;i<V.length;i++)assert(!R[i]===K[i].some(c=>(c&S)===c))}
 }
 return {checks,forms,assignments,physical_graphs:graphs,random_abstract_dags:500}
}
console.log(check());
