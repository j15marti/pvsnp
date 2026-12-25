// node check_masked_verifier.js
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
      count[w[1]]++;solutions++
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
console.log({frames,candidates,solutions,gates})
})()
