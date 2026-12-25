// Run with node check_shift_feedback.js. Low index is the least significant bit.
(function () {
function check(p) { if (!p) throw Error("check failed") }
function parity(x) {
  let r=0
  for (; x; x&=x-1) r^=1
  return r
}
function H(n,x,y) {
  let z=0
  for (let j=0;j<n/4;j++) z|=parity(x & (y>>>j))<<j
  return z
}
function perm(n,x,b) {
  for(let i=0;i<n/2;i++) if((b>>i&1) && ((x^(x>>1))>>(2*i)&1)) x^=3<<(2*i)
  return x
}
function f(m,z) {
  const bit=i=>z>>(i%m)&1
  let b=0
  for(let i=0;i<2*m;i++) b|=((bit(i)&bit(i+1))^bit(i+2))<<i
  return b
}
function roots(n,x,y) {
  let r=[]
  for(let z=0;z<1<<(n/4);z++) if(H(n,perm(n,x,f(n/4,z)),y)===z) r.push(z)
  return r
}
let good=0,yes=0,second=0,empty=0,multi=0,checks=0
for(let y=0;y<512;y++) {
  const A=y&255,B=y>>1
  const rows=[A,B,A^B]
  const rank=rows.every(r=>(r^(r>>1))&85)
  const heavy=rows.every(r=>r&(r-1))
  if(rank) good++
  const planted=Array(256).fill(0),counts=Array(64).fill(0)
  for(let u=0;u<256;u++) planted[perm(8,u,f(2,H(8,u,y)))]++
  for(let x=0;x<256;x++) {
    const r=roots(8,x,y)
    check(planted[x]===r.length)
    if(!r.length) empty++
    if(r.length>1) multi++
    if(rank) {yes+=+(r.length>0); second+=r.length*r.length}
    for(const z of r) for(let i=0;i<8;i++) counts[16*z+2*i+(x>>i&1)]++
  }
  if(heavy) for(const c of counts) {check(c===32);checks++}
}
check(second<=2*512*256 && yes*second>=(good*256)**2 && empty && multi)
console.log({good,yes,second,empty,multi,checks})
// Find a single YES input defeating four predictors, including the no-swap correlation.
let seed=29
function draw(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed}
for(let t=0;t<1000;t++) {
  const x=draw()>>>8,y=draw()>>>3,r=roots(24,x,y)
  const predictions=[0,63,H(24,x,y),x&63]
  if(r.length===1 && !predictions.includes(r[0]) && new Set(predictions).size===4) {
    console.log({x,y,r,predictions});return
  }
}
throw Error("missing example")
})()
