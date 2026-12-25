// Run with Node.js, no dependencies. Finite checks only.
"use strict";
function check(x) { if (!x) throw Error("failed assertion"); }
function rank(rows) {
  const b = [];
  for (let x of rows) while (x) {
    const i = 31-Math.clz32(x);
    if (!b[i]) { b[i] = x; break; }
    x ^= b[i];
  }
  return b.filter(Boolean).length;
}
function span(rows) {
  let S = [0];
  for (const x of rows) S = S.concat(S.map(y => x^y));
  return S;
}
// Each row's least set bit is its pivot. Free entries lie to its right.
function* spaces(n) {
  for (let mask=0;mask<1<<n;mask++) {
    const b=[],free=[];
    for (let i=0;i<n;i++) if ((mask>>i)&1) {
      for (let j=i+1;j<n;j++) if (!((mask>>j)&1)) free.push([b.length,j]);
      b.push(1<<i);
    }
    for (let m=0;m<1<<free.length;m++) {
      const a=b.slice();
      free.forEach(([i,j],p)=>{if ((m>>p)&1) a[i]|=1<<j;});
      yield a;
    }
  }
}
function quotient(g) {
  let ds=0,zs=0;
  const subs=[...spaces(g)];
  for (const D of spaces(2*g)) {
    ds++;
    const S=span(D), cols=[], classes={};
    for (let i=0;i<g;i++) {
      const triple=[];
      for (const c of [1,3,2]) {
        const h=Math.min(...S.map(v=>v^(c<<(2*i))));
        triple.push(h);
        if (h) classes[h]=(classes[h]||0)^(1<<i);
      }
      cols.push(triple);
    }
    for (const Z of subs) {
      const sig=cols.map((_,i)=>Z.reduce((s,z,j)=>s|(((z>>i)&1)<<j),0));
      function sum(bits) {return sig.reduce((s,v,i)=>s^(((bits>>i)&1)?v:0),0);}
      if (Object.values(classes).some(c=>sum(c))) continue;
      zs++;
      const piv=Z.map(z=>31-Math.clz32(z&-z));
      const B=piv.filter(i=>cols[i].filter(v=>v===0).length===1);
      check(rank(B.map(i=>sig[i]))===B.length);
      check(2*Z.length<=D.length+B.length);
      const e=Math.max(Math.ceil(D.length/2),B.length);
      check(2*Z.length<=3*e);
    }
  }
  return [ds,zs];
}
function degreeTwo() {
  const pins=[0xaaaa,0xcccc,0xf0f0,0xff00];
  const terms=[65535,...pins];
  pins.forEach((x,i)=>pins.slice(0,i).forEach(y=>terms.push(x&y)));
  const Q=span(terms), affine=span(terms.slice(0,5));
  const S=new Set(Q), simple=new Set();
  for(const x of affine) for(const y of affine) simple.add(x&y);
  let nontrivial=0;
  for(const a of Q) for(const b of Q) {
    const c=a&b;
    if (!S.has(c)||!c||!(a^c)||!(b^c)||!(65535^a^b^c)) continue;
    check(simple.has(c)); nontrivial++;
  }
  return [Q.length*Q.length, nontrivial];
}
for (let g=1;g<=3;g++) console.log("triples, D, (D,Z)",g,...quotient(g));
console.log("quadratic operand pairs, four-cell quadratic products",...degreeTwo());
