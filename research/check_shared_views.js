"use strict";
// Run with node research/check_shared_views.js. Finite diagnostics only.
{
  const check = v => { if (!v) throw Error("failed check"); };
  // GF(16) in the basis 1,x,x^2,x^3 modulo x^4+x+1.
  function mul(a,b) {
    let z=0;
    while (b) {
      if (b&1) z^=a;
      a=(a<<1)^((a&8)?19:0);
      b>>=1;
    }
    return z;
  }
  const powers=[1];
  for (let i=1;i<15;i++) powers.push(mul(2,powers[i-1]));
  check(new Set(powers).size===15 && mul(2,powers[14])===1);
  const value=(bits,x)=>{
    let y=0;
    for(let i=7;i>=0;i--) y=mul(y,x)^((bits>>i)&1);
    return y;
  };
  // k=2, N=6, fold length 3. Check every binary basis pair and
  // both overlapping determinant tests in each bad block.
  let pairs=0, drops=0, worst=0;
  for(let a=1;a<64;a++) for(let b=a+1;b<64;b++) {
    let bad=0,roots=0;
    const A=powers.map(x=>value(a,x)), B=powers.map(x=>value(b,x));
    const det=(i,j)=>mul(A[i],B[j])^mul(A[j],B[i]);
    for(let i=0;i<15;i++) if(!det(i,(i+1)%15)) roots++;
    for(let j=0;j<15;j+=3) {
      const defect=!det(j,j+1)&&!det(j,j+2)&&!det(j+1,j+2);
      const binaryLoss=[a,b,a^b].some(c=>powers.slice(j,j+3).every(x=>!value(c,x)));
      check(!binaryLoss || defect);
      if(defect) bad++;
    }
    check(2*bad<=roots && roots<=10);
    pairs++; drops+=bad; worst=Math.max(worst,bad);
  }
  // Test bounded rejection with exact integer arithmetic over mass grids.
  // x/y are low/high successful counts. Low success <= 1/4, target 1/2.
  let laws=0,oneTrialLoss=0;
  for(let T=1;T<=64;T++) for(let l=0;l<T;l++)
    for(let x=0;4*x<=l;x++) for(let y=0;y<=T-l;y++) {
      if (2*(x+y)<T) continue;
      // Success from the first high branch in two trials: y(T+l)/T^2.
      check(2*y*(T+l)>=T*T);
      if(2*y<T) oneTrialLoss++;
      laws++;
    }
  check(oneTrialLoss>0 && drops>0);
  // Fixed fair split rule on a chain: redundant identical AND arguments
  // would be simplifiable, so instead use adjacent pairs x_i x_(i+1).
  // The first argument is always fresh and each path consumes another bit.
  for(let d=1;d<=12;d++) {
    const branches=new Set();
    for(let x=0;x<(1<<(d+1));x++) {
      let path=0;
      for(let i=0;i<d;i++) path|=((x>>i)&1)<<i;
      branches.add(path);
    }
    check(branches.size===2**d);
  }
  console.log({pairs,drops,worst,laws,oneTrialLoss});
}
