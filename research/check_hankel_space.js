// node check_hankel_space.js
(function(){
function ok(v){ if(!v)throw Error("failed check") }
function rank(h,r,c) {
 const piv=[];let k=0
 for(let i=0;i<r;i++){
   let a=(h>>>i)&((1<<c)-1)
   while(a){
     const j=31-Math.clz32(a)
     if(!piv[j]){piv[j]=a;k++;break}
     a^=piv[j]
   }
 }
 return k
}
let low=0,all=0
for(let r=2;r<=8;r++)for(let c=r;c<=r+1;c++){
 const n=r+c-1,d=r>>1,mask=(1<<(2*d-1))-1
 const seq=new Map()
 for(let h=0;h<1<<n;h++){
   const z=rank(h,r,c);all++
   if(z>=d)continue
   const p=h&mask,k=rank(p,d,d)
   ok(k<=z)
   if(k===z) {ok(!seq.has(p));seq.set(p,h)}
 }
 for(let h=0;h<1<<n;h++){
   const z=rank(h,r,c)
   if(z>=d)continue
   const p=h&mask,k=rank(p,d,d),delta=h^seq.get(p)
   ok(seq.has(p))
   const t=delta?n-(31-Math.clz32(delta&-delta)):0
   ok(k+t===z);low++
 }
}
// All subspaces of the 6 coefficient positions in a 3 x 4 matrix
let spaces=0
function rec(members,pivot){
 const d=Math.log2(members.length)
 const weight=members.reduce((s,h)=>s+2**(-rank(h,3,4)),0)
 let count=0
 for(let a=0;a<8;a++)for(let b=0;b<16;b++){
   const prod=(a&1?b:0)^(a&2?b<<1:0)^(a&4?b<<2:0)
   if(members.every(h=>{let p=0;for(let z=h&prod;z;z&=z-1)p^=1;return !p}))count++
 }
 ok(weight===count*members.length/128);spaces++
 if(d && d<=3)ok(weight>=1)
 for(let i=pivot+1;i<6;i++)for(let h=1<<i;h<2<<i;h++){
   if(members.some(v=>v&&(h&(1<<(31-Math.clz32(v))))))continue
   rec(members.concat(members.map(v=>v^h)),i)
 }
}
rec([0],-1)
ok(spaces===2825)
// Explicit divisor upper bound using a degree price of 1/u
function price(m,u){
 let h=m/u
 for(let i=1;i<u;i++){
   let best=0
   for(let e=1;e*i<=m;e++)best=Math.max(best,Math.log2(1+e)-e*i/u)
   h+=2**i*best
 }
 return h
}
const table=[64,128,256,512,1024].map(d=>{
 let u=1
 for(let j=2;j<=12;j++)if(price(2*d-2,j)<price(2*d-2,u))u=j
 const h=Math.ceil(price(2*d-2,u))
 return {d,u,h,guaranteedBits:d-Math.ceil(Math.log2(1+(d+1)*(2+2**(h-1))))}
})
// Construction C. Compare all target pairs produced by the original and relabelled equations.
const mod=(x,s)=>(x%s+s)%s
const gcd=(a,b)=>b?gcd(b,a%b):a
function mult(s,D){
 const g=D.reduce((v,a)=>gcd(v,a),s),m=s/g
 if(m===1)return
 const Q=Math.floor((m-1)**.25)
 for(let k=1;k<=Q**4;k++){
  const delta=D.map(d=>mod(k*(d/g),m)).map(z=>Math.min(z,m-z))
  if(delta.some(z=>z*Q>=m))continue
  ok(Math.max(...delta)>=gcd(k,m))
  ok(gcd(k,m)*Q<m)
  return
 }
 throw Error("no multiplier")
}
let relabels=0, orders=0
for(let s=1;s<=4;s++)for(let wire=0;wire<s**6;wire++){
 let v=wire
 const [P,S,H,T,J,U]=Array.from({length:6},()=>{let x=v%s;v=Math.floor(v/s);return x})
 const D=[P+H,P+T-S,S+J,S+U-P].map(x=>mod(x,s))
 mult(s,D)
 for(let x=0;x<1<<(2*s);x++){
   const a=i=>(x>>mod(i,s))&1,b=i=>(x>>(s+mod(i,s)))&1
   const c=i=>a(i+P)&b(i+S)
   const A=i=>a(i+P),B=i=>b(i+S),C=i=>A(i)&B(i)
   for(let i=0;i<s;i++){
     ok((a(i+P)^(c(i+P+H)&b(i+P+T)))===(A(i)^(C(i+D[0])&B(i+D[1]))))
     ok((b(i+S)^(c(i+S+J)&a(i+S+U)))===(B(i)^(C(i+D[2])&A(i+D[3]))))
   }
   relabels++
 }
}
for(let s=5;s<=300;s++)for(let i=0;i<12;i++){
 mult(s,[i+1,17*i+3,i*i+4,11*i+2].map(x=>x%s));orders++
}
// Check frontier merging against complete enumeration of reduced equations.
function solve(m,D,u,v,W){
 const a=(x,i)=>x[mod(i,m)]&1,b=(x,i)=>x[mod(i,m)]>>1
 const c=(x,i)=>a(x,i)&b(x,i)
 const valid=(x,i)=>((a(x,i)^(c(x,i+D[0])&b(x,i+D[1])))===u[i]
 &&(b(x,i)^(c(x,i+D[2])&a(x,i+D[3])))===v[i])
 let states=[[]]
 for(let j=0;j<m;j++){
  let next=new Map()
  const checkAt=[]
  for(let i=0;i<m;i++)if(Math.max(i,...D.map(d=>mod(i+d,m)))===j)checkAt.push(i)
  for(let x of states)for(let z=0;z<4;z++){
   const y=x.concat(z)
   if(checkAt.every(i=>valid(y,i)))next.set(y.slice(0,2*W).join('')+'|'+y.slice(-2*W).join(''),y)
  }
  states=[...next.values()]
 }
 for(const x of states)for(let i=0;i<m;i++)ok(valid(x,i))
 for(let h=0;h<4**m;h++){
  const x=Array.from({length:m},(_,i)=>(h>>(2*i))&3)
  if(x.every((_,i)=>valid(x,i)))return states.length>0
 }
 return !states.length
}
let frontier=0
for(let j=0;j<24;j++){
 const m=6
 const D=[-1,0,1,j%3-1]
 const u=Array.from({length:m},(_,i)=>(j*41>>i)&1)
 const v=Array.from({length:m},(_,i)=>(j*17>>i)&1)
 ok(solve(m,D,u,v,1));frontier++
}
console.log({all,low,spaces,table,relabels,orders,frontier})
})()
