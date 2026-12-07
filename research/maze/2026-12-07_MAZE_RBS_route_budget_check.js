function run(){
const assert=(x,msg)=>{if(!x)throw Error(msg)};
let seed=1492351;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
let graphs=0,traces=0,reachChecks=0,sectionChecks=0,learnChecks=0,rounds=0;
function maze(m,a,unsat){
 const W=m+2,V=[],E=[];const node=(kind)=>{V.push(kind);return V.length-1};
 const edge=(u,v,l=null,init=0,op=1,slot=null)=>{E.push({u,v,l,init,op,slot});};
 const p=node("port"),p2=node("port"),mer=node("merge"),A=node("split"),B=node("split"),C=node("split"),D=node("split"),M=node("merge");
 const F=()=>node("F");edge(p,mer,null,0,1,0);edge(p2,mer,null,0,1,1);edge(mer,A);
 edge(A,B,"P",1,1);edge(A,C);edge(B,M,"N",1,0,1);edge(B,F());edge(C,D,"P",1,0);edge(C,F());edge(D,M,"N",1,1,0);edge(D,F());
 const main=node("split"),bad1=node("split"),bad2=node("split");edge(M,main);edge(main,bad1);edge(bad1,bad2,"P");edge(bad1,F());edge(bad2,F());
 const S=Array.from({length:m},()=>Array.from({length:W},()=>node("split")));
 const J=Array.from({length:m},()=>Array.from({length:W},()=>node("merge")));
 edge(main,S[0][0],"P");
 let d=node("split");edge(bad2,d,"N");
 for(let j=1;j<W-1;j++){edge(d,S[0][j],"P");if(j===W-2)edge(d,S[0][j+1]);else{const z=node("split");edge(d,z);d=z}}
 for(let i=0;i<m;i++)for(let j=0;j<W;j++){
   for(let b=0;b<2;b++)edge(S[i][j],J[i][(j+(b!==((a>>i)&1)?1:0))%W],b?"P":null,0,1,b);
   if(i<m-1)edge(J[i][j],S[i+1][j]);else edge(J[i][j],node(j===(unsat?m+1:0)?"T":"F"));
 }
 const out=V.map(()=>[]),inc=V.map(()=>[]);
 E.forEach((e,i)=>{e.id=i;out[e.u].push(e);inc[e.v].push(e)});
 assert(E.filter(e=>e.l).length===m*W+W+5,"door count");
 for(let i=0;i<V.length;i++){assert(out[i].length+inc[i].length<=3,"degree");if(V[i]==="split")assert(inc[i].length===1&&out[i].length===2&&out[i].filter(e=>e.l).length===1,"split");if(V[i]==="merge")assert(inc[i].length===2&&out[i].length===1,"merge")}
 const indeg=inc.map(x=>x.length),queue=indeg.flatMap((x,i)=>x===0?[i]:[]),top=[];
 for(let i=0;i<queue.length;i++){const u=queue[i];top.push(u);for(const e of out[u])if(--indeg[e.v]===0)queue.push(e.v)}
 assert(top.length===V.length,"DAG");graphs++;
 return {V,E,out,top,p,p2,main,S,J,M};
}
function traceTree(G,start){
 const {V,E,out}=G;const map=new Map();
 function visit(u,bits,commit,history,act,clock,slot){
  const kind=V[u];let gated=out[u].find(e=>e.l);
  let h=history+"|"+kind+(kind==="merge"?":"+slot:kind==="split"?":"+gated.l+bits[gated.id]:"");
  if(kind==="F"||kind==="T"){map.set(act,{h,clock,success:kind==="T"});return}
  for(const e of out[u]){
   if(e.l&&!bits[e.id])continue;
   let b=bits.slice(),c={...commit};
   if(e.l){if(!(e.l in c)){c[e.l]=e.op;for(const other of E)if(other.id!==e.id&&other.l===e.l)b[other.id]=e.op}b[e.id]=0}
   visit(e.v,b,c,h,act+(kind==="split"?(e.l?"1":"0"):""),clock+(kind==="split"),e.slot);
  }
 }
 visit(start,E.map(e=>e.init),{},"","",0,null);return map;
}
function reach(G,x){const R=G.V.map(()=>false);for(const u of G.top.slice().reverse()){R[u]=G.V[u]==="T"||G.out[u].some(e=>(!e.l||(e.l==="P"?x:!x))&&R[e.v])}return R[G.main]}
for(let m=1;m<=6;m++){
 const U=maze(m,0,true);const u=traceTree(U,U.p);
 assert(!reach(U,0)&&!reach(U,1),"U DP");reachChecks+=2;
 for(let a=0;a<2**m;a++){
  const G=maze(m,a,false);const g=traceTree(G,G.p);
  assert(!reach(G,0)&&reach(G,1),"SAT DP");reachChecks+=2;
  assert(g.size===u.size,"trace leaves");
  let hits=0;
  for(const [word,t] of g){const other=u.get(word);assert(other&&other.clock===t.clock,"clock");if(t.success){hits++;assert(word.length===m+3&&word.startsWith("111"),"complete true prefix");assert(t.clock===m+3&&other.h===t.h.slice(0,-1)+"F","terminal only");}else assert(t.h===other.h,"nonhit trace");traces++}
  assert(hits===1,"unique path");
 }
}
const enabled=(l,x)=>l===0||Boolean(x&(1<<(Math.abs(l)-1)))===(l>0);
function DP(S,x){const n=S.length,R=Array(n+2).fill(false);R[n]=true;for(let i=n-1;i>=0;i--){const [a,b,l]=S[i];R[i]=R[a]||(enabled(l,x)&&R[b])}return R[0]}
function maxGates(S){const n=S.length,R=Array(n+2).fill(-Infinity);R[n]=0;for(let i=n-1;i>=0;i--){const [a,b]=S[i];R[i]=Math.max(R[a],1+R[b])}return R[0]}
function schedules(n,k){const A=[];function rec(i,c,mask){if(i===n){A.push(mask);return}rec(i+1,c,mask);if(c<k)rec(i+1,c+1,mask|(1<<i))}rec(0,0,0);return A}
function probe(S,x,k){for(const mask of schedules(S.length,k)){let i=0,step=0;while(i<S.length){const [a,b,l]=S[i];if(mask&(1<<step)){if(!enabled(l,x)){i=S.length+1;break}i=b}else i=a;step++}if(i===S.length)return true}return false}
function terms(v,k){const A=[];function rec(i,t){if(i===v){A.push(t);return}rec(i+1,t);if(t.length<k){rec(i+1,t.concat(i+1));rec(i+1,t.concat(-i-1))}}rec(0,[]);return A}
function satTerm(t,x){return t.every(l=>enabled(l,x))}
for(let trial=0;trial<700;trial++){
 const v=2+rnd(3),k=1+rnd(Math.min(v,3)),q=1+rnd(4),Ss=[];
 for(let j=0;j<q;j++){
  let S;do{let n=1+rnd(6);S=Array.from({length:n},(_,i)=>[i+1+rnd(n+1-i),i+1+rnd(n+1-i),(rnd(2)?1:-1)*(1+rnd(v))])}while(maxGates(S)>k);Ss.push(S)
 }
 for(const S of Ss)for(let x=0;x<2**v;x++){assert(DP(S,x)===probe(S,x,k),"physical bounded schedule vs DP");sectionChecks++}
 const A=terms(v,k),L=Ss.map(()=>A.slice());let result=false,steps=0;
 while(true){let x=-1;for(let a=0;a<2**v;a++)if(L.every(ts=>ts.some(t=>satTerm(t,a)))){x=a;break}
  if(x<0)break;steps++;let j=Ss.findIndex(S=>!probe(S,x,k));if(j<0){result=true;break}const old=L[j].length;L[j]=L[j].filter(t=>!satTerm(t,x));assert(L[j].length<old,"strict progress");
  for(let a=0;a<2**v;a++)for(let z=0;z<q;z++)if(DP(Ss[z],a))assert(L[z].some(t=>satTerm(t,a)),"optimistic inclusion");
 }
 assert(steps<=q*A.length+1,"round bound");assert(result===Array.from({length:2**v},(_,a)=>a).some(a=>Ss.every(S=>DP(S,a))),"learn result");learnChecks++;rounds+=steps;
}
return {graphs,traces,reachChecks,sectionChecks,learnChecks,rounds,failures:0}
}
console.log(run());
