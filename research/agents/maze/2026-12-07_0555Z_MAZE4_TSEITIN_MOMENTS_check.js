// MAZE-FEL-4 moment controls
const result = (function checkMoments(){
 const graphs=[
 [[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],
 Array.from({length:9},(_,i)=>[Math.floor(i/3),3+i%3]),
 Array.from({length:8},(_,v)=>[0,1,2].map(b=>[v,v^(1<<b)])).flat().filter(([a,b])=>a<b)
 ];
 let checks=0,assignmentChecks=0;
 const eq=(a,b)=>{checks++;if(JSON.stringify(a)!==JSON.stringify(b))throw Error("mismatch "+JSON.stringify([a,b]));};
 const choose=(n,k)=>{if(k<0||k>n)return 0;let r=1;for(let i=1;i<=k;i++)r=r*(n-i+1)/i;return Math.round(r);};
 const results=[];
 for(const E of graphs){
  const h=Math.max(...E.flat())+1,v=E.length;
  const supports=Array.from({length:h},(_,i)=>E.map((e,j)=>e.includes(i)?j:-1).filter(j=>j>=0));
  const F=[];
  for(let c=0;c<=1;c++){
   const clauses=supports.flatMap((S,i)=>Array.from({length:8},(_,z)=>z).filter(z=>(((z&1)^((z>>1)&1)^((z>>2)&1))!==(i===0?c:0))).map(z=>S.map((e,j)=>[e,(z>>j)&1])));
   const counts=Array(h+1).fill(0),occ=Array.from({length:v},()=>[0,0]);
   for(const C of clauses)for(const [e,b] of C)occ[e][b]++;
   const overlap={};
   for(let i=0;i<clauses.length;i++)for(let j=0;j<i;j++){
    const m=new Map(clauses[i]);let conflict=false;for(const [e,b] of clauses[j]){if(m.has(e)&&m.get(e)!==b)conflict=true;m.set(e,b);}
    const size=conflict?0:2**(v-m.size);overlap[size]=(overlap[size]??0)+1;
   }
   for(let x=0;x<2**v;x++){
    const Z=clauses.filter(C=>C.every(([e,b])=>((x>>e)&1)===b)).length;counts[Z]++;assignmentChecks++;
   }
   for(let z=0;z<=h;z++)eq(counts[z],z%2===c?choose(h,z)*2**(v-h+1):0);
   const moments=Array.from({length:h+1},(_,j)=>counts.reduce((a,k,z)=>a+k*choose(z,j),0));
   for(let j=0;j<h;j++)eq(moments[j],choose(h,j)*2**(v-j));
   F.push({counts,occ,overlap,moments});
  }
  eq(F[0].occ,F[1].occ);eq(F[0].overlap,F[1].overlap);eq(F[0].moments.slice(0,h),F[1].moments.slice(0,h));eq(F[1].counts[0],0);eq(F[0].counts[0],2**(v-h+1));
  results.push({h,v,q:4*h,satAssignments:F[0].counts[0],matchedMomentOrders:h-1});
 }
 return {checks,assignmentChecks,results};
})();
console.log(JSON.stringify(result));
