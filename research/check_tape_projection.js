// node research/check_tape_projection.js
// Tiny exhaustive tests of the estimator, independent of the frame emitter.
(function () {
"use strict"
function check(v){if(!v)throw Error("check failed")}
const list=(n,f)=>Array.from({length:n},(_,i)=>f(i))
function parity(x){let p=0;while(x){p^=1;x&=x-1}return p}
let seed=71
function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
const R=3,C=4,T=3,D=R+C-1,M=R+C,mask=(1<<M)-1
// Low bits in u are free, remaining bank bits fixed in v. Tape bits always free.
// Each equation is shift combination h plus affine coefficient a, constant b.
function bit(e,x) {
 let z=e.b^parity(x&e.a)
 for(let i=0;i<R;i++)if((x>>i)&1)
   z^=parity((x>>R)&((1<<C)-1)&(e.h>>(R-1-i)))
 return z
}
function combine(es,s){
 let h=0,a=0,b=0
 es.forEach((e,j)=>{if((s>>j)&1){h^=e.h;a^=e.a;b^=e.b}})
 return {h,a,b}
}
function bias(e,u,v){
 if(e.a>>M)return 0
 // Substitute fixed bits, form linear system for the free part of B.
 const r=Math.min(R,u),c=Math.max(0,u-R),zero=bit(e,v)
 let rows=[],rank=0
 for(let i=0;i<r;i++){
   let t=((e.h>>(R-1-i))&((1<<c)-1))|((bit(e,v^(1<<i))^zero)<<c)
   for(let j=0;j<c;j++)if((t>>j)&1){
     if(rows[j])t^=rows[j]
     else {rows[j]=t;rank++;t=0;break}
   }
   if(t)return 0
 }
 let l=zero<<c
 for(let j=0;j<c;j++)l|=(bit(e,v^(1<<(R+j)))^zero)<<j
 for(let j=0;j<c;j++)if((l>>j)&1){
   if(!rows[j])return 0
   l^=rows[j]
 }
 return (l?-1:1)*2**(-rank)
}
function estimate(es,u,v){
 let s=0
 for(let j=0;j<1<<es.length;j++)s+=bias(combine(es,j),u,v)
 return s/2**es.length
}
let prefixes=0,paths=0,portfolios=0,allTape=0,coins=0,strict=0
for(let k=0;k<48;k++){
 // Two paths predicting all D shifts by affine gates and a shared product.
 const leaves=list(2,()=>{
   let a=rand(1<<(M+T)),b=rand(1<<(M+T))
   let out=list(D,i=>({h:1<<i,a:rand(1<<(M+T)),b:rand(2),g:i?rand(2):1}))
   if(k%4===0)out.forEach(o=>o.a&=mask)
   // Remove one formal multiplication label by an output pivot.
   let es=out.slice(1).map(o=>combine([o,out[0]],1+2*o.g))
   // Eliminate coin coefficients, keeping independent shift combinations.
   let piv=[],free=[]
   for(let e of es){
     let y=e
     for(let j=0;j<T;j++)if((y.a>>(M+j))&1){
       if(piv[j])y=combine([y,piv[j]],3)
       else {piv[j]=y;y=null;break}
     }
     if(y)free.push(y)
   }
   let rho=es.length-free.length
   for(let v=0;v<=mask;v++){
     let count=0
     for(let r=0;r<1<<T;r++){
       let x=v|(r<<M),p=parity(x&a)&parity(x&b)
       let ok=out.every(o=>bit(o,x)===(o.g&p))
       let survives=es.every(e=>!bit(e,x))
       check(!ok||survives)
       if(survives)count++
       if(!ok&&survives)strict++
       paths++
     }
     check(count===(free.every(e=>!bit(e,v))?2**(T-rho):0))
     coins++
   }
   for(let u=0;u<=M;u++)for(let v=0;v<=mask;v+=1<<u){
     let n=0
     for(let r=0;r<1<<T;r++)for(let z=0;z<1<<u;z++)
       if(es.every(e=>!bit(e,v|z|(r<<M))))n++
     check(estimate(es,u,v)===n/2**(u+T))
     prefixes++
   }
   return {es,out,a,b,free}
 })
 function choose(key){
   let v=0
   const score=(u,v)=>leaves.reduce((s,l)=>s+estimate(l[key],u,v),0)
   let start=score(M,0)
   for(let u=M-1;u>=0;u--){
     let a=score(u,v),b=score(u,v|(1<<u))
     check(a+b===2*score(u+1,v))
     if(b<a)v|=1<<u
   }
   check(score(0,v)<=start)
   let good=0
   for(let r=0;r<1<<T;r++){
     let x=v|(r<<M),l=leaves[parity(x&339)],p=parity(l.a&x)&parity(l.b&x)
     if(l.out.every(o=>bit(o,x)===(p&o.g)))good++
   }
   check(good/2**T<=score(0,v))
   if(key==="free"&&start<1){check(!good);allTape++}
 }
 choose("es");choose("free");portfolios++
}
check(allTape>0&&strict>0)
// Full tape rank can leave a compatible tape at every bank pair.
// Use three random output pins for the first three shifts.
let guess=list(T,i=>({h:1<<i,a:1<<(M+i),b:0}))
for(let v=0;v<=mask;v++){
  check(estimate(guess,0,v)===2**(-T))
  let n=0
  for(let r=0;r<1<<T;r++)if(guess.every(e=>!bit(e,v|(r<<M))))n++
  check(n===1)
}
// Each input defeats one tape and each tape fails somewhere.
for(let n=2;n<=16;n++){
 let failures=list(n,i=>list(n,j=>+(i===j)))
 check(failures.every(row=>row.reduce((a,b)=>a+b)===1))
 check(failures[0].every((_,i)=>failures.some(row=>row[i])))
}
console.log({prefixes,paths,coins,portfolios,allTape,strict})
})()