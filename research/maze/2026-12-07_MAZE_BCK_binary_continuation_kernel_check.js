function run() {
 const assert=(v,msg)=>{if(!v)throw Error(msg)}
 function sat(n,F,pins=[]){
  const idx=l=>2*(Math.abs(l)-1)+(l<0?1:0), m=2*n
  const r=Array.from({length:m},(_,i)=>Array.from({length:m},(_,j)=>i===j))
  for(const c of [...F,...pins.map(x=>[x])]){
   if(!c.length)return false
   const a=idx(c[0]), b=idx(c[c.length-1])
   r[a^1][b]=r[b^1][a]=true
  }
  for(let k=0;k<m;k++)for(let i=0;i<m;i++)if(r[i][k])for(let j=0;j<m;j++)if(r[k][j])r[i][j]=true
  for(let i=0;i<m;i+=2)if(r[i][i+1]&&r[i+1][i])return false
  return true
 }
 function clauses(n){let C=[[]];for(let i=1;i<=n;i++)for(let s of [-1,1]){C.push([s*i]);for(let j=i+1;j<=n;j++)for(let t of [-1,1])C.push([s*i,t*j])}return C}
 const lt=(x,l)=>l===0||Boolean(x&(1<<(Math.abs(l)-1)))===(l>0)
 function mask(n,F){let v=0;for(let x=0;x<2**n;x++)if(F.every(c=>c.some(l=>lt(x,l))))v|=1<<x;return v>>>0}
 function union(n,A,B,C){
  const K=C.filter(c=>!sat(n,A,c.map(l=>-l))&&!sat(n,B,c.map(l=>-l)))
  let exact=true
  outer:for(const a of A)for(const b of B)if(sat(n,K,[...a,...b].map(l=>-l))){exact=false;break outer}
  return [K,exact]
 }
 function compile(n,G){
  const C=clauses(n), F=[[[]],[]], E=[true,true]
  for(let i=2;i<G.length;i++){
   const [a,b,l]=G[i];const [K,ex]=union(n,F[a],l?[...F[b],[l]]:F[b],C)
   F.push(K);E.push(!sat(n,K)||(E[a]&&E[b]&&ex))
  }return [F,E]
 }
 function actual(n,G){let R=[0,(2**(2**n)-1)>>>0];for(let i=2;i<G.length;i++){const [a,b,l]=G[i];let lm=0;for(let x=0;x<2**n;x++)if(lt(x,l))lm|=1<<x;R.push((R[a]|(R[b]&lm))>>>0)}return R}
 let closureChecks=0,unionChecks=0,dagChecks=0,nodeChecks=0,certified=0,allBij=0,seed=314159
 const n=3,C=clauses(n),cm=C.map(c=>mask(n,[c])), all=255
 const hull=r=>cm.reduce((h,m)=>((r&~m)===0?h&m:h),all)
 const rel=[]
 for(let r=0;r<=all;r++){
  let maj=true
  for(let a=0;a<8;a++)for(let b=0;b<8;b++)for(let c=0;c<8;c++)if((r>>a&1)&&(r>>b&1)&&(r>>c&1)){const m=(a&b)|(a&c)|(b&c);if(!(r>>m&1))maj=false}
  assert(maj===(hull(r)===r),"majority")
  closureChecks++
  if(maj)rel.push([r,C.filter((c,i)=>(r&~cm[i])===0)])
 }
 for(const [a,A] of rel)for(const [b,B] of rel){const [K,e]=union(n,A,B,C);assert(mask(n,K)===hull(a|b),"union hull");assert(e===(hull(a|b)===(a|b)),"union exact");unionChecks++}
 const rng=k=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%k}
 function check(G){const R=actual(n,G),[F,E]=compile(n,G);for(let i=0;i<G.length;i++){const m=mask(n,F[i]);assert((R[i]&~m)===0,"sound");if(E[i]){assert(m===R[i],"certificate");certified++}nodeChecks++}if(R.every(r=>hull(r)===r)){allBij++;assert(E.every(Boolean),"complete promise")}dagChecks++}
 for(let k=0;k<1500;k++){const G=[null,null];for(let i=2;i<2+1+rng(15);i++)G.push([rng(i),rng(i),rng(6)-3||3]);check(G)}
 function serial(cs){const G=[null,null];let next=1;for(const c of cs.slice().reverse()){let bypass=0;for(const l of c.slice().reverse()){G.push([bypass,next,l]);bypass=G.length-1}next=bypass}return G}
 const bad=serial(Array.from({length:8},(_,x)=>[1,2,3].map((l,i)=>(x>>i&1)?l:-l)))
 check(bad);assert(actual(n,bad).at(-1)===0,"unsat control");assert(mask(n,compile(n,bad)[0].at(-1))===255,"abstraction failure control")
 for(let k=0;k<250;k++){let cs=[];for(let j=0;j<8;j++)cs.push([1+rng(3),1+rng(3)].map(l=>rng(2)?l:-l));const g=serial(cs);check(g);assert(compile(n,g)[1].at(-1),"2CNF control")}
 return {closureChecks,bijunctiveRelations:rel.length,unionChecks,dagChecks,nodeChecks,certified,allBij,discrepancies:0}
}
console.log(run());
