// node research/check_restart_projection.js
// Finite controls on the rank lemma and the two estimators. No dependencies.
'use strict'
function ok(v){if(!v)throw Error("check failed")}
const seq=(n,f)=>Array.from({length:n},(_,i)=>f(i))
function wt(x){let n=0;while(x){x&=x-1;n++}return n}
const par=x=>wt(x)&1
function rank(rows){
 let piv=[],r=0
 for(let a of rows)while(a){
  let j=31-Math.clz32(a)
  if(piv[j])a^=piv[j]
  else{piv[j]=a;r++;break}
 }
 return r
}
let ranks=0,pads=0
// All pairs of Boolean functions on three variables, modulo affine functions.
// Truth-table columns for 1,x,y,z,xy,xz,yz,xyz.
const col=seq(8,j=>seq(8,i=>+((i&j)===j)<<i).reduce((a,b)=>a|b,0))
const aff=[0,1,2,4].map(i=>col[i])
for(let a=0;a<256;a++)for(let b=0;b<256;b++){
 const residual=f=>seq(8,i=>((f>>i&1)^par(i&((f>>1&1)|((f>>2&1)<<1)|((f>>4&1)<<2)))^((f&1)*(1^par(i))))<<i).reduce((s,z)=>s|z,0)
 const f=residual(a),g=residual(b)
 ok(rank([...aff,a,b])-4===rank([f,g]))
 ok(rank([f|256,g|512])===2)
 ranks++
}
for(let x=0;x<16;x++){
 let [a,b,c,d]=seq(4,i=>x>>i&1)
 ok((((a^b)&(c^d))^(a&c)^(a&d)^(b&c)^(b&d))===0)
 pads++
}
// Three consecutive shifts, R=16, budget q=3. Tiny analogue of the free shares.
// Bits in the prefix are the low bits. One circuit predicts all shares zero.
const R=16,C=18,q=3,mask=(1<<R)-1
const rows=B=>[B&mask,(B>>1)&mask,(B>>2)&mask]
const sum=(a,h)=>a.reduce((x,y,i)=>x^((h>>i&1)*y),0)
const values=(A,B)=>rows(B).reduce((x,y,i)=>x|(par(A&y)<<i),0)
const choose=seq(R+1,n=>{let s=1;return seq(n+1,i=>i?(s=s*(n+1-i)/i):1)})
let triangular=0
function penalty(B,m){
 let s=0
 for(let h=1;h<8;h++){
  let n=Math.max(0,Math.min(R,m-(31-Math.clz32(h))))
  let u=wt(sum(rows(B),h)&((1<<n)-1))
  s+=choose[R-n].slice(0,Math.max(0,1+q-u)).reduce((a,b)=>a+b,0)/2**(R-n)
 }
 return s
}
// Exactly tabulate E_A of the circuit event, then average the B suffix.
// The general polynomial method for the circuit is checked by check_tape_projection.js.
let costs=seq(1<<C,b=>2**(-rank(rows(b))))
let counts=seq(1<<C,b=>seq(7,i=>+(wt(sum(rows(b),i+1))<=q)).reduce((a,b)=>a+b,0))
function pair(a){return seq(a.length/2,i=>(a[i]+a[i+a.length/2])/2)}
let mean=[costs]
for(let m=C;m>=0;m--){
 counts.forEach((x,b)=>{ok(penalty(b,m)===x);triangular++})
 if(m){counts=pair(counts);mean.unshift(pair(mean[0]))}
}
function pick(n,score){
 let x=0,bound=score(x,0)
 for(let i=0;i<n;i++){
  let a=score(x,i+1),b=score(x|(1<<i),i+1)
  ok((a+b)/2===bound)
  if(b<a)x|=1<<i
  bound=Math.min(a,b)
 }
 return x
}
const B=pick(C,(b,m)=>mean[m][b]+penalty(b,m))
ok(!penalty(B,C))
const H=rows(B)
// Two one-bit restarts. Query A_0, A_(1+A_0), then reread A_0.
// A coin supplies the last choice. The frontier retains A_0.
// The repeated probe counts against q but the DAG reuses its remembered value.
const predict=(x,y,r,s)=>x^((y^r)<<1)^((x^y^r^s)<<2)
function tree(s){
 const leaves=seq(8,out=>({out}))
 const child=x=>({test:1+x,next:[0,1].map(y=>({test:R,next:[0,1].map(r=>leaves[predict(x,y,r,s)])}))})
 return {test:0,next:[child(0),child(1)]}
}
const roots=[tree(0),tree(1)]
// Weighted character sum with smoothing of skipped variables.
function event(root,v,m){
 let ans=0
 for(let h=0;h<8;h++){
  let sign=sum(H,h),memo=new Map()
  function rec(node){
   if(memo.has(node))return memo.get(node)
   if(node.out!==undefined)return {support:0,z:1-2*par(node.out&h)}
   let b=node.test,children=node.next.map(rec)
   let support=children[0].support|children[1].support|(1<<b),z=0
   for(let a=0;a<2;a++){
    let p=b<m?+((v>>b&1)===a):0.5
    let t=children[a],skip=support&~((1<<b)|t.support)
    if(skip&sign&~((1<<m)-1))continue
    z+=p*t.z*(1-2*(par(skip&sign&v)^(a&(sign>>b))))
   }
   let val={support,z};memo.set(node,val);return val
  }
  let t=rec(root),left=sign&~t.support
  if(!(left&~((1<<m)-1)))ans+=t.z*(1-2*par(left&v))
 }
 return ans/8
}
let prefixChecks=0
for(let s=0;s<2;s++){
 let z=seq(1<<R,A=>{
   let x=A&1,y=A>>(1+x)&1
   return [0,1].filter(r=>predict(A&1,y,r,s)===values(A,B)).length/2
 })
 for(let m=R;m>=0;m--){
  z.forEach((a,v)=>{if(m<=8||v%173===0){ok(a===event(roots[s],v,m));prefixChecks++}})
  if(m)z=pair(z)
 }
 ok(z[0]===1/8)
}
function score(v,m){
 const fixed=(1<<m)-1
 let a=0
 for(let h=0;h<8;h++){
  let row=sum(H,h)
  if(!(row&~fixed))a+=(1-2*par(row&v))/8
 }
 return a+roots.reduce((z,t)=>z+event(t,v,m),0)
}
const A=pick(R,score)
ok(score(A,R)===0&&values(A,B)!==0)
console.log({ranks,pads,triangular,prefixChecks,A,B,answer:values(A,B),score:score(A,R)})
