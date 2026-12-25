// node research/check_coupled_masks.js
// Finite checks of the local arguments, not a construction of the large extractors.
"use strict";
function check(b) {if (!b) throw Error("check failed");}
function bit(x) {let y=0; while(x) {x&=x-1;y^=1;}return y;}
let seed=29;
function rand(n) {
  seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;
  return (seed>>>0)%n;
}
function mul(a,b) {
  let c=0;
  while(b){if(b&1)c^=a;b>>=1;a<<=1;if(a&8)a^=11;}
  return c;
}
let tests={characters:0,parities:0,successfulPivots:0,derivativeCells:0,circuits:0};
const G=[];
for(let y=0;y<64;y++) {
  let a=y&7,b=y>>3,x=1,v=0;
  for(let i=0;i<4;i++){x=mul(x,a);v|=bit(b&x)<<i;}
  G.push(v);
}
for(let e=1;e<16;e++)for(let l=0;l<64;l++) {
  let sum=0;
  for(let y=0;y<64;y++) sum+=(-1)**(bit(G[y]&e)^bit(l&y));
  check(Math.abs(sum)<=32);tests.characters++;
}
// On h=3, r=3, test all nonzero parities and all four V coordinates.
for(let e=1;e<128;e++){
  let varies=false;
  for(let tag=0;tag<=4;tag++) {
    let observed=0;
    for(let u=0;u<8;u++){
      let w=u;
      for(let i=1;i<=4;i++)w|=((u>>(tag===i?1:0))&1)<<(i+2);
      observed|=1<<bit(w&e);
    }
    if(observed===3)varies=true;
  }
  check(varies);tests.parities++;
}
// Inputs, including one constant bit, precede 7 AND labels.
// Make the three successful equations true at a random anchor,
// then check every successful input under reverse elimination.
for(let trial=0;trial<1000;trial++) {
  let gates=Array.from({length:7},(_,i)=>[rand(64<<i),rand(64<<i)]);
  function evaluate(x,piv) {
    let w=32|x;
    for(let i=0;i<7;i++) {
      const [a,b]=gates[i],slot=6+i;
      const v=piv[slot]===undefined?(bit(w&a)&bit(w&b)):bit(w&piv[slot]);
      w|=v<<slot;
    }
    return w;
  }
  const anchor=evaluate(rand(32),{});
  const rows=Array.from({length:3},()=>{
    const row=rand(8192);
    return row^(bit(row&anchor)<<5);
  });
  const piv={};
  for(let row of rows) {
    while(row>=64) {
      const i=31-Math.clz32(row);
      if(piv[i]===undefined){piv[i]=row^(1<<i);break;}
      row^=piv[i]^(1<<i);
    }
  }
  for(let x=0;x<32;x++) {
    let w=evaluate(x,{});
    if(rows.every(row=>!bit(w&row))){
      check(w===evaluate(x,piv));tests.successfulPivots++;
    }
  }
}
// n=7, k=6, one prefix AND. Enumerate the entire cube and every
// nonzero shift. Compute the true maximum bias on every hyperplane
// parallel to that shift and on the whole space.
const N=128,F=Array.from({length:N},()=>rand(2));
let eta=0;
for(let d=1;d<N;d++)for(let mask=0;mask<N;mask++)if(!bit(mask&d)) {
  let sums=[0,0];
  for(let x=0;x<N;x++)sums[bit(mask&x)]+=(-1)**(F[x]^F[x^d]);
  eta=Math.max(eta,Math.max(...sums.map(Math.abs))/(mask?64:128));
}
check(eta<1);
for(let j=0;j<=3;j++)for(let rep=0;rep<80;rep++){
  const a=rand(N),b=rand(N),c=rand(256),K=1<<(2*j);
  const rows=Array.from({length:2*j},()=>rand(256));
  const J=Array.from({length:K},()=>rand(2)); // even arbitrary suffix functions
  const T=[],errors=[],counts=Array(K).fill(0);
  for(let x=0;x<N;x++) {
    const w=x|((bit(a&x)&bit(b&x))<<7);
    const z=rows.reduce((v,row)=>2*v+bit(row&w),0);
    T.push(z);counts[z]++;errors.push(F[x]^bit(c&w)^J[z]);
  }
  for(let d=1;d<N;d++){
    const mask=bit(d&a)?(bit(d&b)?a^b:b):a;
    const coll=[0,0],size=[0,0],sign=[0,0];
    for(let x=0;x<N;x++){
      const id=bit(mask&x);size[id]++;
      if(T[x]===T[x^d]){
        coll[id]++;sign[id]+=(-1)**(errors[x]^errors[x^d]);
      }
    }
    for(let i=0;i<2;i++)if(size[i]){
      check(coll[i]===0||coll[i]===size[i]);
      check(Math.abs(sign[i])<=eta*coll[i]);tests.derivativeCells++;
    }
  }
  const P=counts.reduce((u,v)=>u+v*v,0)/N**2;
  const M=Math.max(...counts)/N,delta=errors.reduce((a,b)=>a+b,0)/N;
  check(4*M*delta>=(1-eta)*(P-1/N));
  check(delta>=(1-eta)*(1-K/N)/(4*Math.sqrt(K)));
  check((1-2*delta)**2<=K*(1/N+eta*(P-1/N)));
  tests.circuits++;
}
// Heavy fiber with 6 distinct, shared-input products at n=12.
const skew=Array(64).fill(0);
for(let x=0;x<4096;x++) skew[(x&1)?(x>>1)&63:0]++;
const skewP=skew.reduce((s,m)=>s+m*m,0)/4096**2;
check(skewP>=1/4 && skew.every(x=>x>0));
console.log({tests,eta,skewP});
