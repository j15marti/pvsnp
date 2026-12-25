// node research/check_odd_trace.js
"use strict";
(() => {
  const check = x=>{ if(!x)throw Error("regression"); };
  const bit=(x,i)=>x>>i&1;
  let cells=0,graphs=0,fibers=0,configs=0;
  // Each setting of the two base edges, two edited edges and second sum
  // has odd preimage size. First sum is also checked by the upper tree.
  for(let base=0;base<4;base++) {
    const freq=Array(8).fill(0);
    for(let x=0;x<64;x++) {
      const [u,v,w,z,s,t]=Array.from({length:6},(_,i)=>bit(x,i));
      let a=u&v,b=w&z,c=s&t;
      const e=base^a^(2*b);
      freq[e+4*(b^c)]++;
      const aa=bit(base^e,0),bb=bit(base^e,1);
      check((aa^bb)===(a^b) && (bb^(s?t:0))===(b^c));
      cells++;
    }
    check(freq.every(n=>n%2===1));
  }
  // Exhaust l=2: two groups of two paired vertices, two compulsory singles.
  // Pack the eight edited edges low, then the four edges between groups,
  // then the last compulsory edge. Count transversal decision modulo two.
  let yes=0;
  const table = [];
  for(let x=0;x<8192;x++){
    let accepted=false;
    for(let i=0;i<2;i++)for(let j=2;j<4;j++){
      if(bit(x,12)&&bit(x,8+2*i+j-2)&&bit(x,2*i)&&bit(x,2*i+1)
        &&bit(x,2*j)&&bit(x,2*j+1))accepted=true;
    }
    table.push(+accepted);yes+=+accepted;graphs++;
  }
  check(yes%2===1);
  // Odd-lift computation by grouping raw inputs by edited graph.
  const pre=[3,1];
  for(let base=0;base<256;base++)for(let target=0;target<16;target++){
    let parity=0;
    for(let G=0;G<8192;G++)if(table[G]){
      let count=1;
      for(let i=0;i<4;i++){
        const a=bit(base^G,4*(i>>1)+(i&1));
        const b=bit(base^G,4*(i>>1)+2+(i&1));
        count*=pre[a]*pre[b]*pre[bit(target,i)^b];
      }
      parity^=count%2;
    }
    check(parity===1);fibers++;
  }
  // Check the 1/log recurrence obstruction for selected sizes (sanity only).
  for(let t=8;t<=128;t++){
    let l=2**t,p=Math.ceil(l/(t*t));
    const budget=x=>3*x*x+(3*x)*(3*x-1)/2;
    const lower=x=>budget(x)-x;
    check(budget(l)/lower(l-p)<=1+6/(t*t)); configs++;
  }
  console.log({cells,graphs,yes,fibers,configs});
})();