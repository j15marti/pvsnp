// node check_masked_diagonals.js
(function () {
function ok(v) { if(!v) throw Error("check failed") }
const vec=(n,f)=>Array.from({length:n},(_,i)=>f(i))
const zeros=n=>vec(n,()=>0)
let seed=23
function coin(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed>>>31}
function frame(core,x,A,B) {
  const L=2*core.length,R=A.length,p=R+L,m=2*p,n=4*m
  ok(R>=4*L && R%8===0 && B.length===p-1)
  const X=zeros(n),Y=zeros(n+m-1),F=vec(n/2,()=>[0,0,0])
  Y[m-1]=Y[2*m-1]=1
  A.forEach((v,i)=>X[3*m+i]=v)
  B.forEach((v,i)=>Y[3*m+i]=Y[3*m+p+i]=v)
  core.forEach(([op,a,b],i)=>{
    for(let h=0;h<2;h++)for(let t=0;t<2;t++) {
      const j=2*i+h*p,k=(t+1)*m-2-j
      if(op==='pin'){if(!h&&!t)X[k]=X[k+1]=x[a];continue}
      if(op==='free'&&!h)continue
      const inv=+(!h&&!t)
      X[k]=1^inv;X[k+1]=inv
      if(op==='free')F[k/2]=[0,0,2*i+t*p]
      if(op==='nand')F[k/2]=[2*a+h*p,2*b+t*p,0]
      if(op==='test')F[k/2]=[j,2*a+t*p,t?2*a+h*p:j]
    }
  })
  function apply(z){
    const U=X.slice()
    F.forEach(([a,b,c],i)=>{if((z[a]&z[b])^z[c]){
      const k=i*2;U[k]=X[k+1];U[k+1]=X[k]
    }})
    return vec(m,j=>U.reduce((s,u,i)=>s^(u&Y[i+j]),0))
  }
  return {m,p,apply}
}
let diagonals=0
function audit(core,A,B,z) {
 const L=2*core.length,R=A.length,p=R+L
 function mask(j){return A.reduce((s,a,i)=>s^(a&(B[i+j]||0)),0)}
 function eq(a,b){ok(a===b);diagonals++}
 for(let k=0;k<R;k++){
  const j=L+k
  eq(z[p+j],mask(j))
  eq(z[j]^z[p+j],mask(j-p))
 }
 core.forEach(([op,a],i)=>{
   const j=2*i
   eq(z[j]^z[j+1],mask(j)^mask(j+1))
   if(op==='pin')eq(z[p+j],mask(j))
   if(op==='free')eq(z[j],mask(j))
   if(op==='test')eq(z[j]^z[2*a]^1,mask(j))
 })
}
let frames=0,candidates=0,solutions=0
const core=[['pin',0],['free'],['nand',0,1],['test',2]]
for(let trial=0;trial<12;trial++) {
  const A=vec(32,coin),B=vec(39,coin)
  for(let x=0;x<2;x++){
    const {m,p,apply}=frame(core,[x],A,B)
    const count=[0,0]
    // Every switch depends only on these eight coordinates.
    for(let v=0;v<256;v++){
      const z=zeros(m)
      for(let i=0;i<8;i++)z[2*(i%4)+(i>>2)*p]=(v>>i)&1
      const out=apply(z)
      candidates++
      if(!vec(8,i=>2*(i%4)+(i>>2)*p).every(j=>out[j]===z[j]))continue
      ok(apply(out).every((b,i)=>b===out[i]))
      const w=vec(4,i=>out[2*i]^out[2*i+p])
      ok(w[0]===x && !(x&w[1]) && w[2]===1 && w[3]===0)
      ok(out[2]===A.reduce((s,a,i)=>s^(a&B[i+2]),0))
      audit(core,A,B,out);count[w[1]]++;solutions++
    }
    ok(count[0]===1 && count[1]===1-x);frames++
  }
}
// Local gate equations including all choices of masks and input shares
let gates=0
for(let v=0;v<32;v++){
  const [a,A,b,B,M]=vec(5,i=>(v>>i)&1)
  const u=M^1^(a&b)^(a&B),U=M^(A&b)^(A&B)
  ok((u^U)===(1^((a^A)&(b^B))))
  let count=0
  for(let t=0;t<2;t++)for(let T=0;T<2;T++){
    if(t===(M^1^(t&(a^A))^t^a) && T===(M^(T&(a^A))^T^A)) count++
  }
  ok(count===(a^A));gates++
}
function rank(rows){
 let pivots={},r=0
 for(let v of rows){
   while(v){
    const p=v&-v
    if(pivots[p])v^=pivots[p]
    else{pivots[p]=v;r++;break}
   }
 }
 return r
}
let matrices=0
for(let m=1;m<=5;m++)for(let n=m;n<=m+3;n++){
 const bins=zeros(m+1)
 for(let c=0;c<1<<(m+n-1);c++){
   const rows=vec(m,i=>(c>>i)&((1<<n)-1))
   bins[rank(rows)]++
   matrices++
 }
 for(let t=0;t<m;t++)ok(bins.slice(0,t+1).reduce((a,b)=>a+b,0)===4**t)
}
function beta(R,d){
 let u=2**(-R)
 for(let t=0;t<R;t++)u+=2**(-t-1)*Math.min(1,2**(2*t-d))
 return u
}
for(let d=1;d<=32;d++)ok(beta(16,d)<=1.5*2**(-d/2))
ok(beta(16,1)===.75 && beta(16,2)===.625 && beta(16,3)===.4375)
// Random triangular pivot substitutions on shared nonlinear circuits.
// Each condition is a parity of AND labels equal to a known constant.
let checks=0
for(let sample=0;sample<200;sample++){
  const gates=vec(7,i=>vec(2,()=>vec(i+4,coin)))
  function run(x,rows){
    const v=[1,x&1,(x>>1)&1,(x>>2)&1]
    const dot=a=>a.reduce((s,b,j)=>s^(b&v[j]),0)
    gates.forEach(([a,b],i)=>v.push(rows[i]?dot(rows[i]):dot(a)&dot(b)))
    return v
  }
  const sol=run(sample%8,[])
  const rows={}
  const input=vec(5,()=>{
    let a=vec(11,coin)
    a[0]=0
    a[0]=a.reduce((s,b,j)=>s^(b&sol[j]),0)
    return a
  })
  for(let a of input){
    for(let i=6;i>=0;i--)if(a[4+i]){
      if(!rows[i]){rows[i]=a.slice(0,4+i);break}
      a=a.map((b,j)=>j===4+i?0:b^(rows[i][j]||0))
    }
  }
  ok(Object.keys(rows).length===rank(input.map(a=>a.slice(4).reduce((s,b)=>s*2+b,0))))
  for(let x=0;x<8;x++){
    const v=run(x,[])
    if(input.every(a=>!a.reduce((s,b,j)=>s^(b&v[j]),0))){
      ok(run(x,rows).every((b,j)=>v[j]===b));checks++
    }
  }
}
console.log({frames,candidates,solutions,gates,diagonals,matrices,checks})
})()
