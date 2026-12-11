// Finite algebraic sanity checker; Node.js. No asymptotic verifier benchmark.
function run() {
 let seed=0x1ad90407; const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
 const parity=x=>{let p=0;while(x){p^=1;x&=x-1}return p};
 const pull=(r,A)=>{let v=0;for(let i=0;i<A.length;i++)if(r>>i&1)v^=A[i];return v};
 const basis=(rs,D)=>{let a=Array(D).fill(0);for(let r of rs)for(let i=D-1;i>=0;i--)if(r>>i&1){if(a[i])r^=a[i];else{a[i]=r;break}}return a.filter(Boolean)};
 const inspan=(v,rs,D)=>basis([...rs,v],D).length===basis(rs,D).length;
 const image=(v,P,Q,D)=>{for(let mask=0;mask<2**P.length;mask++){let x=0,y=0;for(let j=0;j<P.length;j++)if(mask>>j&1){x^=P[j];y^=Q[j]}if(x===v)return y}return null};
 const apply=(A,x)=>A.reduce((v,r,i)=>v|(parity(r&x)<<i),0);
 let cases=0,states=0,checks=0,mutations=0,acceptedMutations=0,errors=0,maxWord=0;
 for(let it=0;it<2000;it++){
  let D=2+rnd(5),mask=2**D-1,one=1<<(D-1),nodes=[];
  for(let i=0;i<3;i++)nodes.push({A:Array.from({length:D},(_,k)=>k===D-1?one:rnd(mask+1)),C:Array.from({length:rnd(D+1)},()=>rnd(mask+1)),word:[i]});
  for(let i=3;i<10;i++){let a=rnd(i),b=rnd(i);const Y=nodes[a],Z=nodes[b];nodes.push({a,b,A:Z.A.map(r=>pull(r,Y.A)),C:basis([...Y.C,...Z.C.map(r=>pull(r,Y.A))],D),word:[...Y.word,...Z.word]})}
  const root=nodes.length-1,L=rnd(mask+1);let P=nodes.map(()=>[]),G=nodes.map(n=>basis(n.C,D));P[root]=basis([L],D);
  for(let j=root;j>=3;j--){let {a,b}=nodes[j];P[b]=basis([...P[b],...P[j]],D);P[a]=basis([...P[a],...P[j].map(r=>pull(r,nodes[b].A)),...G[b]],D)}
  let Q=P.map((rs,j)=>rs.map(r=>pull(r,nodes[j].A)));
  const check=(G,Q)=>{
   for(let j=0;j<nodes.length;j++){
    const n=nodes[j];
    if(j<3){if(n.C.some(r=>!inspan(r,G[j],D)))return false;for(let i=0;i<P[j].length;i++)if(pull(P[j][i],n.A)!==Q[j][i])return false}
    else{const {a,b}=n;if(G[a].some(r=>!inspan(r,G[j],D)))return false;
     for(const r of G[b]){const s=image(r,P[a],Q[a],D);if(s===null||!inspan(s,G[j],D))return false}
     for(let i=0;i<P[j].length;i++){const s=image(P[j][i],P[b],Q[b],D);if(s===null||image(s,P[a],Q[a],D)!==Q[j][i])return false}
    }
   }return image(L,P[root],Q[root],D)!==null;
  };
  if(!check(G,Q))errors++;checks++;cases++;maxWord=Math.max(maxWord,nodes[root].word.length);
  const direct=x=>{let y=x;for(const j of nodes[root].word){if(nodes[j].C.some(r=>parity(r&y)))return null;y=apply(nodes[j].A,y)}return parity(L&y)};
  for(let x=one;x<=mask;x++){const out=direct(x),ok=!G[root].some(r=>parity(r&x));states++;if(ok!==(out!==null)||ok&&parity(image(L,P[root],Q[root],D)&x)!==out)errors++}
  for(let k=0;k<4;k++){let QQ=Q.map(rs=>rs.slice()),GG=G.map(rs=>rs.slice());let arr=rnd(2)?QQ:GG;let j=rnd(arr.length);if(arr[j].length)arr[j][rnd(arr[j].length)]^=1<<rnd(D);else arr[j].push(0); // only mutate dimensions when adding a harmless guard; skip Q length change
   if(QQ.some((rs,j)=>rs.length!==P[j].length))continue;
   mutations++;if(check(GG,QQ)){acceptedMutations++;for(let x=one;x<=mask;x++)if(!GG[root].some(r=>parity(r&x))){const out=direct(x);if(out===null||parity(image(L,P[root],QQ[root],D)&x)!==out)errors++}}
  }
 }
 return {cases,states,checks,mutations,acceptedMutations,maxWord,errors};
}
const result=run(); console.log(JSON.stringify(result,null,2)); if(result.errors) process.exitCode=1;
