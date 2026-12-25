"use strict";
// Run with node research/check_cyclic_mask.js.
// A finite verifier table, not an implementation of an asymptotic extractor.
{
  function check(ok) { if(!ok) throw Error("check failed"); }
  const range=n=>Array.from({length:n},(_,i)=>i);
  const wt=x=>x.toString(2).split("1").length-1;
  function degree(a) {
    const b=a.slice();
    for(let i=1;i<b.length;i*=2) for(let j=0;j<b.length;j++)
      if(j&i) b[j]^=b[j^i];
    return Math.max(...b.map((v,i)=>v?wt(i):-1));
  }
  // One center, two pairs, one triple and two singleton core parts.
  const parts=[[0],[1,2],[3,4],[5,6,7],[8],[9]];
  function clique(mask,d,yes) {
    if(wt(mask)!==parts.length) return false;
    if(parts.some(P=>P.filter(u=>mask>>u&1).length>1)) return false;
    if((mask&1) && (mask>>(5+d)&1)) return false;
    return yes || (mask&768)!==768;
  }
  let seed=143;
  function draw() {
    seed=(Math.imul(seed,1664525)+1013904223)>>>0;
    return (seed>>>16)%3;
  }
  const table=range(32*12).map(draw);
  const ok=(z,r,c)=>table[12*z+3*r+c]!==c;
  let accepted=0,minChoices=12,checks=0;
  const image=new Set(), phi=range(5).map(()=>Array(512).fill(0));
  for(const z of range(32)){
    let count=0;
    for(const yes of [true,false]) for(const mask of range(1024)){
      const r=((mask>>2)&1)+2*((mask>>4)&1);
      const c=(mask&128)?2:(mask&64)?1:0;
      const d=table[12*z+3*r+c];
      const want=1+(1<<(1+(r&1)))+(1<<(3+(r>>1)))+(1<<(5+c))+768;
      check(clique(mask,d,yes)===(yes && mask===want && c!==d));
      checks++;
      if(clique(mask,d,yes)) {
        image.add(z);count++;
        for(const i of range(5)) phi[i][z+32*r+128*c]=(z>>i)&1;
      }
    }
    minChoices=Math.min(minChoices,count);accepted+=count;
  }
  check(image.size===32 && minChoices>0);
  for(const col of phi) check(col.reduce((u,v)=>u+v)*2**degree(col)>=512);
  // Enumerate every affine pair-choice rule with each constant color.
  const affine=(a,z)=>(wt(a&z)&1)^(a>>5);
  let rules=0,best=0;
  for(const c of range(3)) for(const a of range(64)) for(const b of range(64)){
    let successes=0;
    for(const z of range(32)) successes+=Number(ok(z,affine(a,z)+2*affine(b,z),c));
    best=Math.max(best,successes);rules++;
  }
  // Modular rounding, for the extraction step before statistical error.
  for(const t of range(8).slice(1)){
    const M=3**t,B=2**(4*t);
    let hits=0;
    for(let j=0;j<M;j++){
      let x=j,good=true;
      for(let l=0;l<t;l++){if(x%3===0) good=false;x=Math.floor(x/3);}
      if(good) hits+=Math.floor(B/M)+Number(j<B%M);
    }
    check(Math.abs(hits*M-B*2**t)<=M*M);
  }
  console.log({checks,accepted,minChoices,image:image.size,rules,best,outOf:32});
}
