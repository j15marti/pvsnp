#!/usr/bin/env node
"use strict";
// Finite checks of local envelope inclusion, not a complexity separation.
let soundChecks=0, accepted=0;
for(let rule=0;rule<256;rule++){
 const f=(a,b,c)=>(rule>>((a<<2)|(b<<1)|c))&1;
 for(let code=0;code<729;code++){
  let d=code,A=[],Z=[];
  for(let i=0;i<3;i++){A.push(1+d%3);d=Math.floor(d/3)}
  for(let i=0;i<3;i++){Z.push(1+d%3);d=Math.floor(d/3)}
  let valid=true;
  for(let p=0;p<3&&valid;p++)for(let a=0;a<2;a++)for(let b=0;b<2;b++)for(let c=0;c<2;c++){
   if((A[(p+2)%3]>>a&1)&&(A[p]>>b&1)&&(A[(p+1)%3]>>c&1)&&!(Z[p]>>f(a,b,c)&1))valid=false;
  }
  if(!valid)continue;
  accepted++;
  for(let x=0;x<8;x++){
   const bits=[x&1,x>>1&1,x>>2&1];
   if(!bits.every((v,p)=>A[p]>>v&1))continue;
   for(let p=0;p<3;p++){
    const y=f(bits[(p+2)%3],bits[p],bits[(p+1)%3]);
    if(!(Z[p]>>y&1))throw Error("width-one inclusion failure");
    soundChecks++;
   }
  }
 }
}
let trials=0,checks=0,strictWiden=0,seed=314159;
const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed};
for(let rule=0;rule<256;rule++)for(let state=0;state<16;state++){
 const R=4,f=(a,b,c)=>(rule>>((a<<2)|(b<<1)|c))&1;
 let x=Array.from({length:R},(_,i)=>(state>>i)&1);
 let A=x.map((v,p)=>(1<<((v<<1)|x[(p+1)%R]))|(rand()&15));
 trials++;
 for(let t=0;t<3;t++){
  let Z=Array(R).fill(0);
  for(let p=0;p<R;p++)for(let z=0;z<16;z++){
   const a=z>>3&1,b=z>>2&1,c=z>>1&1,d=z&1;
   if((A[(p+R-1)%R]>>(a*2+b)&1)&&(A[p]>>(b*2+c)&1)&&(A[(p+1)%R]>>(c*2+d)&1))Z[p]|=1<<(2*f(a,b,c)+f(b,c,d));
  }
  x=x.map((v,p)=>f(x[(p+R-1)%R],v,x[(p+1)%R]));
  for(let p=0;p<R;p++){
   const mask=1<<((x[p]<<1)|x[(p+1)%R]);
   if(!(Z[p]&mask))throw Error("width-two inclusion failure");
   checks++;if(Z[p]!==mask)strictWiden++;
  }
  A=Z;
 }
}
if(accepted!==29302||soundChecks!==145200||trials!==4096||checks!==49152||strictWiden!==40583)throw Error("unexpected audit counts");
console.log(JSON.stringify({ruleCount:256,envelopePairs:256*729,consecutionValidPairs:accepted,widthOneMembershipChecks:soundChecks,widthTwoTrials:trials,widthTwoMembershipChecks:checks,widthTwoStrictWidenings:strictWiden,failures:0},null,2));
