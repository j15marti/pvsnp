// Run with Node.js. Finite checks, not a proof of asymptotic claims.
function main(){
 const pop=x=>{let s=0;while(x){x&=x-1;s++}return s};
 const subsets=(n,k)=>Array.from({length:1<<n},(_,i)=>i).filter(i=>pop(i)<=k);
 const stats={meetFamilies:0,polynomialWitnessChecks:0,dagInstances:0,closureChecks:0,feedbackQueries:0,retainedKernelChecks:0,cliqueInstances:0};
 for(let fam=1;fam<256;fam++){
  const F=Array.from({length:8},(_,i)=>i).filter(i=>(fam>>i)&1);
  if(F.some(x=>F.some(y=>!((fam>>(x&y))&1))))continue;
  stats.meetFamilies++;
  const least=s=>{const L=F.filter(x=>(x&s)===s);return L.length?L.reduce((x,y)=>x&y,7):null};
  for(let p=0;p<256;p++){
   let d=0;for(let j=0;j<8;j++)if((p>>j)&1)d=Math.max(d,pop(j));
   const evalP=x=>{let v=0;for(let j=0;j<8;j++)if(((p>>j)&1)&&(x&j)===j)v^=1;return v};
   const bank=subsets(3,d).map(least).filter(x=>x!==null);
   for(const w of F)if(evalP(w)){
    if(!bank.some(x=>(x&w)===x&&evalP(x)))throw Error("meet-polynomial coverage");
    stats.polynomialWitnessChecks++;
   }
  }
 }
 let seed=20261207;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
 const violated=(x,c)=>(x&c[0])===c[0]&&(c[1]<0||!((x>>c[1])&1));
 function closure(H,pins){let x=pins;for(;;){let old=x;for(const c of H){if((x&c[0])===c[0]){if(c[1]<0)return null;x|=1<<c[1]}}if(x===old)return x}}
 for(let z=0;z<600;z++){
  const n=4+rnd(4),m=1<<n,V=4+rnd(5),H=[];
  for(let j=0;j<rnd(12)+4;j++){let body=rnd(m);if(rnd(3))body=(1<<rnd(n))|(1<<rnd(n));H.push([body,rnd(n+1)-1])}
  const all=Array.from({length:m},(_,i)=>i).filter(x=>!H.some(c=>violated(x,c)));
  const c=rnd(4),A=Array.from({length:c},()=>[rnd(m),rnd(2)]);
  const ok=x=>A.every(([a,b])=>(pop(a&x)&1)===b);
  const edges=Array.from({length:V},()=>[]);
  for(let i=0;i<V-1;i++)for(let j=i+1;j<V;j++)if(rnd(4)===0)edges[i].push([j,rnd(2*n+1)-n]);
  // label 0 ordinary; +/- (index+1) is literal.
  function reach(x){const R=Array(V).fill(false);R[V-1]=true;for(let i=V-2;i>=0;i--)R[i]=edges[i].some(([j,l])=>R[j]&&(l===0||Boolean((x>>(Math.abs(l)-1))&1)===(l>0)));return R[0]}
  const longest=Array(V).fill(-Infinity);longest[V-1]=0;for(let i=V-2;i>=0;i--)for(const [j,l] of edges[i])longest[i]=Math.max(longest[i],longest[j]+Number(l>0));
  const K=Math.min(n,c+Math.max(0,longest[0]));
  let Klearn=[],bank=[];
  const pins=subsets(n,K);
  for(const s of pins){
   const actual=closure(H,s),F=all.filter(x=>(x&s)===s),truth=F.length?F.reduce((x,y)=>x&y,m-1):null;
   if(actual!==truth)throw Error("Horn closure");stats.closureChecks++;
   let attempts=0;
   for(;;){
    const x=closure(Klearn,s);
    if(x===null){if(actual!==null)throw Error("false UNSAT");break}
    attempts++;stats.feedbackQueries++;
    const bad=H.find(h=>violated(x,h));
    if(!bad){if(x!==actual)throw Error("nonleast accepted");bank.push(x);break}
    Klearn.push(bad);
   }
   if(attempts>n+1)throw Error("feedback bound");
  }
  for(const s of pins){if(closure(Klearn,s)!==closure(H,s))throw Error("kernel mismatch");stats.retainedKernelChecks++}
  if(bank.some(x=>ok(x)&&reach(x))!==all.some(x=>ok(x)&&reach(x)))throw Error("DAG coverage");
  stats.dagInstances++;
 }
 // 3 colors, 2 vertices each, all 4096 cross-edge graphs.
 const pairs=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)if((i>>1)!==(j>>1))pairs.push([i,j]);
 for(let g=0;g<1<<pairs.length;g++){
  const H=[];for(let i=0;i<3;i++)H.push([(3<<(2*i)),-1]);
  for(let j=0;j<pairs.length;j++)if(!((g>>j)&1)){const [a,b]=pairs[j];H.push([(1<<a)|(1<<b),-1])}
  let witness=false;for(let x=0;x<64;x++)if([0,1,2].every(i=>(pop(x&(3<<(2*i)))&1)===1)&&!H.some(c=>violated(x,c)))witness=true;
  let clique=false;for(let i=0;i<2;i++)for(let j=2;j<4;j++)for(let k=4;k<6;k++){const v=[i,j,k];if(v.every((a,z)=>v.slice(z+1).every(b=>((g>>pairs.findIndex(([u,w])=>u===a&&w===b))&1)===1)))clique=true}
  if(witness!==clique)throw Error("clique reduction");stats.cliqueInstances++;
 }
 return stats;
}
console.log(JSON.stringify(main(),null,2));
