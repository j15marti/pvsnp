"use strict";
// Run with node research/check_uniform_orbit.js. These are finite checks only.
{
  function check(ok) { if (!ok) throw Error("check failed"); }
  function rank(vs) {
    const p = [];
    let r = 0;
    for (let x of vs) while (x) {
      const i = 31 - Math.clz32(x);
      if (p[i]) x ^= p[i];
      else { p[i] = x; r++; break; }
    }
    return r;
  }
  // All binary 2x2 annihilators (redundant generating lists), all S.
  let quotients = 0;
  for (let bits=0; bits<65536; bits++) {
    const H = Array.from({length:4}, (_,i)=>(bits>>(4*i))&15);
    const r = rank(H);
    for (const S of [[],[1],[2],[3],[1,2]]) {
      const K = H.concat(S, S.map(v=>v<<2));
      const k = rank(K);
      for (const d of [1,2]) {
        const bad = [0,1,2,3].filter(v=>2+k-rank([...K,v,v<<2])>=d);
        check(rank(S.concat(bad))<=S.length+Math.floor(r/d));
        quotients++;
      }
    }
  }
  // x^4+x+1, six output bits. Test every nonzero parity.
  function mul(x,y) {
    let a=0;
    while (y) {
      if (y&1) a^=x;
      x=(x<<1)^((x&8)?19:0);
      y>>=1;
    }
    return a;
  }
  let maxBias=0;
  for (let m=1; m<64; m++) {
    let sum=0, roots=0;
    for (let x=0; x<16; x++) {
      let p=0;
      for (let j=5; j>=0; j--) p=mul(p,x)^((m>>j)&1);
      if (!p) roots++;
      for (let y=0; y<16; y++) sum+=(mul(p,y)&1)?-1:1;
    }
    check(sum===16*roots && roots<=5);
    maxBias=Math.max(maxBias,sum/256);
  }
  // H = K6 minus edge 01. Relabel by every permutation.
  function* perms(xs) {
    if (!xs.length) { yield []; return; }
    for (const x of xs) for (const p of perms(xs.filter(y=>y!==x))) yield [x,...p];
  }
  const ps=[...perms([0,1,2,3,4,5])];
  const masks=Array.from({length:64},(_,i)=>i).filter(i=>i.toString(2).split("1").length===5);
  const hit=(m,p)=>!((m&(1<<p[0])) && (m&(1<<p[1])));
  const counts=masks.map(m=>ps.filter(p=>hit(m,p)).length);
  check(ps.length===720 && masks.length===15 && counts.every(c=>c===432));
  for (const a of counts) for (const b of counts) check(25*a*b===9*720*720);
  // Nonuniform joint permutations from one integer modulo (6!)^2.
  const N=2**21, M=720**2, freq=Array(M).fill(0);
  let wins=0;
  for (let i=0;i<N;i++) {
    const j=i%M; freq[j]++;
    if (hit(masks[0],ps[j%720]) && hit(masks[14],ps[Math.floor(j/720)])) wins++;
  }
  const tv=freq.reduce((a,f)=>a+Math.abs(f*M-N),0)/(2*N*M);
  check(Math.abs(wins/N-9/25)<=tv && tv<=M/N);
  // Check bit budgets in the concrete schedule, independent of extractor constants.
  for (let m=5;m<=20;m++) {
    const n=2**m, ell=Math.floor(n/10);
    check(Math.floor(n/m)*m**4>=m*m*3*ell*m+100*m);
  }
  console.log({quotients,maxBias,maskCount:masks.length,success:counts[0]/720,joint:wins/N,tv});
}
