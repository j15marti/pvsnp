// node research/check_operand_prediction.js
// Finite local checks only. No claim of testing the asymptotic extractors.
"use strict";
function ok(x){if(!x)throw Error("check failed");}
function parity(x){let r=0;while(x){r^=1;x&=x-1;}return r;}
let seed=178;
function random(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n;}
let counts={consistency:0,quadratics:0,scalar:0,dual:0,mixture:0};
// All proposed operand tuples and answers. W may select a different
// predictor. Directly compare the quadratic tests with actual execution.
for(let t=0;t<10;t++){
  const gates=Array.from({length:5},(_,i)=>[random(32<<i),random(32<<i)]);
  const out=[random(1024),random(1024)];
  const maps=Array.from({length:4},()=>Array.from({length:6},()=>random(128)));
  function run(x,guess){
    let p=16+x,d=0,pref=0;
    for(let i=0;i<5;i++){
      const [a,b]=gates[i],s=2*(i-2);
      let val=parity(p&a)+2*parity(p&b);
      if(i>=2){
        if(i===2)pref=p;
        d|=val<<s;
        if(guess!==undefined)val=(guess>>s)&3;
      }
      if(val===3)p|=32<<i;
    }
    return {pref,d,w:parity(p&out[0])+2*parity(p&out[1])};
  }
  for(let x=0;x<16;x++){
    const actual=run(x);
    for(let w=0;w<4;w++){
      const l=maps[w].reduce((a,b)=>2*a+parity(actual.pref&b),0);
      for(let z=0;z<64;z++){
        const pred=z^l,sim=run(x,pred);
        ok((sim.w===w&&sim.d===pred)===(actual.w===w&&actual.d===pred));
        counts.consistency++;
      }
    }
  }
}
// 8 input bits, one prefix AND, and one further split, k=6.
// Test every quadratic on the five formal coordinates
// x0,x1,x2,x3,x0*x1 against all output parities.
const features=[];
for(let x=0;x<16;x++){
  const p=x|((x&3)===3?16:0);
  let f=p,index=5;
  for(let i=0;i<5;i++)for(let h=0;h<i;h++) f|=(((p>>i)&(p>>h))&1)<<index++;
  features.push(f);
}
const vals=Array.from({length:256},()=>random(4));
let eta=0;
for(let d=1;d<256;d++)for(let e=1;e<4;e++){
  // Enumerate all derivatives on the cells needed for a given prefix,
  // with all further affine splits preserving d, via Walsh sums.
  const mask=(d&1)?(d&2?3:2):1;
  for(let branch=0;branch<2;branch++){
    const a=vals.map((v,x)=>parity(x&mask)===branch?(-1)**parity((v^vals[x^d])&e):0);
    for(let len=1;len<256;len*=2)for(let b=0;b<256;b+=2*len)
      for(let l=b;l<b+len;l++){const v=a[l];a[l]=v+a[l+len];a[l+len]=v-a[l+len];}
    for(let z=0;z<256;z++)if(z!==0&&z!==mask&&!parity(z&d)){
      eta=Math.max(eta,(Math.abs(a[0])+Math.abs(a[z]))/128);
    }
  }
}
ok(eta<1);
for(let e=1;e<4;e++){
  const signs=Array(16).fill(0);
  for(let x=0;x<256;x++)signs[x&15]+=(-1)**parity(vals[x]&e);
  for(let q=0;q<32768;q++){
  let s=0;
  for(let x=0;x<16;x++)s+=signs[x]*((-1)**parity(features[x]&q));
  ok(s*s<=256*(1+255*eta));counts.quadratics++;
  }
}
const rho=Math.sqrt((1+255*eta)/256);
for(let t=0;t<2000;t++){
  const forms=Array.from({length:3},()=>[random(1024),random(1024),random(1024)]);
  let size=0,hit=0,sign=0;
  for(let x=0;x<256;x++){
    let p=512|x|((x&3)===3?256:0),pass=true,q=0;
    for(const [a,b,c] of forms){
      const y=(parity(p&a)&parity(p&b))^parity(p&c);
      if(y)pass=false;q^=y;
    }
    sign+=(-1)**(q^parity(vals[x]&(1+t%3)));
    if(pass){size++;hit+=Number(vals[x]===(t&3));}
  }
  ok(Math.abs(hit-size/4)<=256*0.75*rho);
  ok(Math.abs(sign)<=256*rho);
}
// Highest ANF coefficient is XOR over the entire cube.
for(let j=1;j<=4;j++)for(let d=3;d<=4;d++){
  const n=(j+1)*d,b=(1<<d)-1;
  let top=0,zero=0;
  for(let x=0;x<(1<<n);x++){
    const p0=(x&b)===b,p1=((x>>d)&b)===b;
    let v=Number(p0&&p1),has=p0||p1;
    for(let i=2;i<=j;i++){
      const a=(x>>(i*d))&b,q=Number((a&(b>>1))===(b>>1));
      v=(v^q)&Number(a===b);has=has||q;
    }
    top^=v;zero+=Number(!has);
  }
  ok(top===1&&zero/(1<<n)>=1-(2+2*(j-1))/(1<<d));counts.scalar++;
}
// Dual distribution weights (a=0,a=1)=(1,2)/3. Every nonzero
// output parity versus every affine readout, including its constant.
for(let j=1;j<=3;j++){
  const n=1<<(2*j);
  for(let e=1;e<(1<<(3*j));e++)for(let l=0;l<4*n;l++){
    let err=0;
    for(let x=0;x<n;x++) {
      let w=x;
      for(let i=0;i<j;i++)w|=Number(((x>>(2*i))&3)===3)<<(2*j+i);
      const y=parity(l&(x+2*n));
      err+=y+2*(y^parity(l&n)^parity(e&w));
    }
    ok(2*err>=n);counts.dual++;
  }
  for(let x=0;x<n;x++)for(let a=0;a<2;a++){
    const s=x&1,t=(x>>1)&1;
    let wrong=0;
    for(let c=0;c<2;c++)wrong+=Number((s^(c&(1^a)))!==(a&s));
    for(let u=0;u<2;u++)for(let v=0;v<2;v++)
      wrong+=Number(((v&a&s)^(u&a&t)^(u&v&a))!==(a&s&t));
    ok(wrong===1);counts.mixture++;
  }
}
console.log({counts,eta});
