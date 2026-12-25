// Run with node research/check_monotone_chain.js
"use strict";
(() => {
  const check = ok => { if (!ok) throw Error("check failed"); };
  let lex = 0, steps = 0, endpoints = 0, masks = 0, pins = 0;
  // All possible actual and frozen transcripts through six NOTs,
  // including arbitrary suffixes once the first discrepancy occurs.
  for (let r=0; r<=6; ++r) {
    const R = 1 << r;
    for (let a=0; a<R; ++a) for (let b=0; b<R; ++b)
      for (let c=0; c<R; ++c) {
        if (a===b ? c!==b : Math.clz32(a^b)!==Math.clz32(c^b)) continue;
        for (let real=0; real<=1; ++real) for (let frozen=0; frozen<=1; ++frozen) {
          if (a===b && real!==frozen) continue;
          check((a+real>b)===(c+frozen>b)); ++lex;
        }
      }
  }
  for(let h=2; h<=5; ++h) {
    const marked = (word,j) => +(!!(word & ((1<<j)-1)));
    for(let j=1; j<=h; ++j) for(let a=0; a<4; ++a)
      for(let b=a; b<4; ++b) for(let old=0; old<(1<<h); ++old)
        for(let out=0; out<(1<<h); ++out) {
          if (a===b && (old & ~out)) continue;
          let delta = b+marked(out,j)-a-marked(old,j-1);
          check(delta>=0 && (out!==(1<<(j-1)) || delta>=1)); ++steps;
        }
    for(let old=1; old<(1<<h); ++old) {
      let possible=0;
      for(let j=0; j<h; ++j) possible+=+((old & ~(1<<j))===0);
      check(possible<=1); ++endpoints;
    }
  }
  // U3798 has 4n^2 parts in each block. Check padding and all small masks
  // at the level of their counts of vertices per block.
  for(let k=1; k<=8; ++k) for(let h=2; h<=8; ++h) {
    const u=2*k*(h-1);
    for(let b=0; b<=k; ++b) for(let c=0; c<=u; ++c) {
      check((2*(b+c)>=2*k*h+u)===(b===k && c===u)); ++masks;
    }
  }
  const op=(d,u,v,z) => !d ? 1^(u&v) :
    ((d&1)&u&v)^(((d>>1)&1)&u&z)^(((d>>2)&1)&v&z)^(((d>>3)&1)&u&v&z);
  for(let x=0;x<=1;++x) {
    check(op(x,1,1,0)===x);
    for(let y=0;y<=1;++y) {
      check(op(x?15:7,1,1,y)===(1^(x&y))); ++pins;
    }
  }
  console.log({lex,steps,endpoints,masks,pins});
})();