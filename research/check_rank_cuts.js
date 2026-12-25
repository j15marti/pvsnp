"use strict";
// Run with node research/check_rank_cuts.js. All arithmetic here is for small examples.
function check(b) { if (!b) throw Error("check failed"); }
const bit = (x,i) => (x >>> i) & 1;
function pop(x) { let n=0; for (;x;x&=x-1) n++; return n; }
const dot = (x,y) => pop(x & y) & 1;
function degree(values) {
  const a=values.slice();
  for(let b=1;b<a.length;b*=2)
    for(let i=0;i<a.length;i++) if(i&b) a[i]^=a[i^b];
  return Math.max(0,...a.map((v,i)=>v?pop(i):0));
}
function family(parts) {
  const choices=[]; let M=0;
  function visit(a) {
    if(a.length<parts.length) {
      for(let i=0;i<parts[a.length];i++) visit(a.concat(i));
      return;
    }
    let mask=0,j=0;
    for(let b=1;b<parts.length;b++) for(let c=0;c<b;c++) {
      mask |= 1<<(j+a[b]*parts[c]+a[c]);
      j+=parts[b]*parts[c];
    }
    M=j; choices.push(mask);
  }
  visit([]);
  // XOR of all nonempty intersections, testing the coefficient of the full monomial.
  let full=0;
  for(let s=1;s<2**choices.length;s++) {
    let z=0;
    choices.forEach((p,i)=>{if(bit(s,i)) z|=p;});
    full^=+(pop(z)===M);
  }
  check(full===1);
  if(M<=12) {
    let odd=0;
    for(let x=0;x<2**M;x++) {
      const yes=choices.filter(p=>(p&x)===p);
      odd^=+(yes.length>0);
      // Fix each possible correct selection in turn. On NO even all marked is harmless.
      for(const a of yes.length?yes:[(1<<M)-1]) {
        let d=0;
        for(const p of choices) d^=+((p&a)===p && (p&x)===p);
        check(d===+(yes.length>0));
      }
    }
    check(odd===1);
  }
  return M;
}
const pins=[[2,2],[2,2,2],[2,2,2,2],[4,1,1],[4,1,1,2]].map(family);
function basis(rows) {
  const b=[];
  for(let v of rows) {
    for(const x of b) v=Math.min(v,v^x);
    if(v) b.push(v);
  }
  return b;
}
const rank = rows => basis(rows).length;
function increment(B,h) {
  let r=0;
  for(let j=0;j<3;j++) {
    const mask=h.reduce((a,v,i)=>a|((v>=j)<<i),0);
    const rows=t=>B.filter((v,i)=>h[i>>1]<=t).map(v=>v&mask);
    r+=rank(rows(j))-rank(rows(j-1));
  }
  return r;
}
function best(B,h) {
  const holes=[];
  for(let i=0;i<6;i++) for(let j=0;j<3;j++)
    if(h[j]<h[i>>1]) holes.push([i,j]);
  let min=4,D;
  for(let s=0;s<2**holes.length;s++) {
    const C=Array(6).fill(0);
    holes.forEach(([i,j],u)=>{C[i]|=bit(s,u)<<j;});
    const r=rank(C.map((v,i)=>v^B[i]));
    if(r<min) { min=r; D=C; }
  }
  check(min===increment(B,h));
  return D;
}
function products(A,B,x,extra,order) {
  let z=0;
  for(const i of order) {
    const f=j=>dot(A[j],x|8)^dot(B[j],z)^extra(j);
    z|=(f(2*i)&f(2*i+1))<<i;
  }
  return z;
}
function gauss(a) {
  // Truth-table version of quadratic elimination on tiny phase spaces.
  for(let u=1;u<a.length;u*=2) for(let v=2*u;v<a.length;v*=2)
    if(a[0]^a[u]^a[v]^a[u|v]) {
      const b=[];
      for(let j=0;j<a.length;j++) if(!(j&(u|v)))
        b.push(a[j]^((a[j]^a[j|u])&(a[j]^a[j|v])));
      return 2*gauss(b);
    }
  return a.every(t=>t===a[0])?a.length*(1-2*a[0]):0;
}
let schedules=0,counts=0;
for(let t=0;t<64;t++) {
  const B=[0,0,t&1,(t>>1)&1,(t>>2)&3,(t>>4)&3];
  const A=[1,2,4,3,5,6].map((v,i)=>v+8*bit(t,i));
  const truth=Array.from({length:8},(_,x)=>dot(7,products(A,B,x,()=>0,[0,1,2])));
  for(let s=0;s<27;s++) {
    const h=[s%3,Math.floor(s/3)%3,Math.floor(s/9)];
    const C=best(B,h),D=B.map((v,i)=>v^C[i]),U=basis(D),r=U.length;
    const R=2**(1+Math.max(...h));
    check(degree(truth)<=R+r*(R-1));
    function coeff(v) {
      for(let j=0;j<2**r;j++)
        if(U.reduce((a,q,i)=>a^(bit(j,i)*q),0)===v) return j;
      throw Error("basis");
    }
    const L=D.map(coeff);
    const order=[0,1,2].sort((a,b)=>h[a]-h[b]);
    const joint=[],hits=Array(8).fill(0);
    for(let w=0;w<2**r;w++) for(let x=0;x<8;x++) {
      const z=products(A,C,x,i=>dot(L[i],w),order);
      const e=w^U.reduce((a,v,i)=>a|(dot(v,z)<<i),0);
      const out=dot(7,z);
      joint.push(e|((1^out)<<r));
      if(!e) { hits[x]++; check(out===truth[x]); }
    }
    check(hits.every(v=>v===1)); schedules++;
    if(s===0) {
      let sum=0;
      for(let a=0;a<2**(r+1);a++) {
        const phase=joint.map(v=>dot(a,v));
        check(degree(phase)<=2);
        sum+=gauss(phase);
      }
      check(sum===2**(r+1)*truth.reduce((a,b)=>a+b,0)); counts++;
    }
  }
}
// All m source products feed all m sinks through a single parity.
for(let m=1;m<=10;m++) {
  const B=Array.from({length:4*m},(_,i)=>i>=2*m && !(i%2)?(1<<m)-1:0);
  check(rank(B)===1);
}
console.log({pins,schedules,counts});
