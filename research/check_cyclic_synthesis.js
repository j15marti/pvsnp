// Run with node research/check_cyclic_synthesis.js. Finite local checks only.
"use strict";
function check(ok) { if (!ok) throw new Error("check failed"); }
function parity(x) {
  let p=0;
  while (x) { p^=1; x &= x-1; }
  return p;
}
function good(x,c,t) {
  for (let i=0;i<t;i++) {
    if (x%3 === c%3) return false;
    x=Math.floor(x/3); c=Math.floor(c/3);
  }
  return true;
}
function oracle(y,b,c2,c,t) {
  if (good(y,c,t)) return y;
  if (!good(b,c,t)) return b;
  if (!good(c2,c,t)) return c2;
  return c;
}
let triples=0, shifts=0, guards=0, tails=0;
for (let t=1;t<=3;t++) {
  const n=2**(4*t);
  for (let c=0;c<3**t;c++) {
    let g=0, goal=0;
    for (let i=0;i<t;i++) goal+=((Math.floor(c/3**i)+1)%3)*3**i;
    for (let z=0;z<n;z++) {
      g+=Number(good(z,c,t));
      const a=37*z%n, r=a^goal^z;
      check(oracle(a^r^z,z,a,c,t)===goal);
      shifts++;
    }
    check(Math.abs(g/n-(2/3)**t)<=3**t/n);
    if(t>2) continue;
    const counts=Array(n).fill(0);
    for (let y=0;y<n;y++) for(let b=0;b<n;b++) for(let d=0;d<n;d++) {
      const out=oracle(y,b,d,c,t);
      check(good(out,c,t)===good(y,c,t));
      counts[out]++;
      triples++;
    }
    const tv=counts.reduce((s,v)=>s+Math.abs(v-n*n),0)/(2*n**3);
    check(tv<=(g/n)**2+1e-12);
  }
}
// A full-word, adaptive, two-query strategy and a final unqueried guess.
for(let seed=0;seed<64;seed++) {
  const t=3,n=4096;
  let hits=0,pmax=0;
  for(let c=0;c<27;c++) {
    let count=0;
    for(let i=0;i<n;i++) count+=Number(good(i,c,t));
    pmax=Math.max(pmax,count);
  }
  for(let s=0;s<n;s++) {
    let state=seed;
    for(let j=0;j<2;j++) {
      let out=oracle(state^s,(state*13)%n,(state*7)%n,state%27,t);
      state=(out*31+state+5)%n;
    }
    hits+=Number(good(state^s,state%27,t));
  }
  check(hits<=3*pmax);
}
for (let r=3;r<=8;r++) for(let l=2;l<r;l++) {
  const n=1<<r, movable=new Set(), forced=new Set();
  for(let start=0;start<r;start++) for(let v=1;v<(1<<l);v++) {
    const S=new Set();
    for(let z=0;z<(1<<l);z++) if(!parity(z&v)) {
      let w=0;
      for(let j=0;j<l;j++) if(z&(1<<j)) w |= 1<<((start+j)%r);
      S.add(w); S.add(w^(n-1));
    }
    check(S.size===(1<<l) && S.has(n-1));
    for(let e=1;e<n;e++) {
      if([...S].some(y=>parity(y&e))) movable.add(e);
      else forced.add(e);
    }
    guards++;
  }
  check(movable.size===n-1 && forced.size===n/2-1);
  for(const e of forced) check(!parity(e));
}
for(let r=3;r<=5;r++) {
  const n=1<<r;
  for(let code=0;code<n**(r-2);code++) {
    let found=false;
    for(let e=1;e<n;e++) if(!parity(e)) {
      let ok=true;
      for(let j=0;j<r-2;j++)
        if(parity(e & (Math.floor(code/n**j)%n))) ok=false;
      if(ok) { found=true; break; }
    }
    check(found); tails++;
  }
}
// Check the two-point affine restriction on every Boolean operand pattern.
for(let i=0;i<4;i++) for(let j=0;j<4;j++) {
  const key=(z)=>((i^j)&1)===0 ? z&1 :
    ((i^j)&2)===0 ? z>>1 : parity(z);
  check(key(i)===key(j));
  for(let z=0;z<4;z++) if(key(z)===key(i)) {
    const a=z&1,b=z>>1;
    const value=((i^j)&1)===0 ? (i&1)*b :
      ((i^j)&2)===0 ? (i>>1)*a : (parity(i)?0:a);
    check(value===a*b);
  }
}
console.log({triples,shifts,guards,tails,adaptiveStrategies:64,operandPairs:16});
