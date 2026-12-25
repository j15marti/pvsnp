// Run with node check_otr4_five.js. This is a regression test, not an exhaustive proof.
"use strict";
let seed = 0x3917ad75;
function random() {
  seed ^= seed << 13;
  seed ^= seed >>> 17;
  seed ^= seed << 5;
  return seed >>> 0;
}
function check(x) { if (!x) throw Error("failed check"); }
function sym(x,y) {
  let a = (((x & 0x55555555) << 1) | ((x & 0xaaaaaaaa) >>> 1)) & y;
  a ^= a >>> 16; a ^= a >>> 8; a ^= a >>> 4;
  return (0x6996 >>> (a & 15)) & 1;
}
function rank(rows) {
  let b = [], r = 0;
  for (let x of rows) while (x) {
    let i = 31-Math.clz32(x);
    if (b[i]) x ^= b[i];
    else { b[i]=x; r++; break; }
  }
  return r;
}
let total=0, swaps=0, doubles=0;
for (let n=2; n<=14; n++) for (let trial=0; trial<2000; trial++) {
  let data = Array.from({length:2*n},(_,i)=>1<<i);
  const steps=1+random()%(5*n);
  for(let h=0; h<steps; h++) {
    let v=random()%(1<<(2*n));
    if(trial%2===0) v &= 15<<(2*(random()%(n-1)));
    data=data.map(x=>sym(x,v)?x^v:x);
  }
  let U=[], lines=Array.from({length:n},(_,i)=>(1+random()%3)<<(2*i));
  for(let i=0;i<n;i++){
    let a=data[2*i],b=data[2*i+1];
    let j=lines.findIndex((_,j)=>!((a|b)&~(3<<(2*j))));
    if(j<0) U.push([a,b,a^b]);
    else lines[j]=0;
  }
  function inside(x){return lines.every(y=>!sym(x,y));}
  for(let u of U) {
    for(let pass=0;pass<=2;pass++){
      let v=u.find(inside);
      if(!v) break;
      check(pass<2);
      if(pass) doubles++;
      let w=u.find(x=>x!==v);
      let J=lines.map((y,i)=>sym(w,y)?i:-1).filter(j=>j>=0);
      let S=lines.map((y,i)=>v&y?i:-1).filter(j=>j>=0);
      let j=S.find(i=>J.length!==1||J[0]!==i) ?? S[0];
      lines[j]=((lines[j]>>>(2*j))%3+1)<<(2*j);
      swaps++;
    }
  }
  check(U.every(u=>!u.some(inside)));
  let L=lines.filter(Boolean),rows=[];
  check(L.length===U.length);
  // Compute the restricted polars independently from the symplectic projections.
  for(let [a,b] of U) {
    let x=0,y=0;
    L.forEach((v,i)=>{x|=sym(a,v)<<i; y|=sym(b,v)<<i;});
    for(let j=0;j<L.length;j++) rows.push(((x>>j&1)*y)^((y>>j&1)*x));
  }
  check(rank(rows)===U.length);
  total++;
}
console.log({total,swaps,doubles});
