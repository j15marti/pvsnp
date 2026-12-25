// node research/check_adaptive_reentry.js
"use strict";
(() => {
  function check(ok){if(!ok) throw Error("check failed");}
  const bit=(x,i)=>(x>>i)&1, pop=x=>x?1+pop(x&(x-1)):0;
  const chain=[];
  for(let i=0;i<4;i++) for(let j=0;j<4;j++){
    if(i===3||j===3||i===2||j===0) continue;
    if((i===0&&j===1)||(i===1&&j===2)) chain.push(i===1?0:1);
  }
  check(chain.length===2);
  let instances=0,groups=0,splices=0,conditions=0,cuts=0;
  for(let e=0;e<16;e++)for(let f=0;f<16;f++){
    const edges=[];
    for(let u=0;u<4;u++)for(let v=0;v<4;v++)
      if(bit(e,2*(u>>1)+(v>>1))&&bit(f,2*(u&1)+(v&1)))edges.push([u,v+4]);
    const yes=x=>edges.some(([u,v])=>bit(x,u)&&bit(x,v));
    const independent=[];
    for(let x=0;x<256;x++){
      let ok=false;
      for(const i of chain)for(const j of chain)for(const k of chain)for(const h of chain)
        if(bit(x,2*i+j)&&bit(x,4+2*k+h)&&bit(e,2*i+k)&&bit(f,2*j+h))ok=true;
      check(ok===yes(x)); instances++;
      if(!ok)independent.push(x);
    }
    if(![6,9,7,11,13,14,15].includes(e)||![6,9,7,11,13,14,15].includes(f))continue;
    // Adaptive second probe. Retain it. Optionally reread pin zero on some continuations.
    for(const adaptive of [false,true]){
      const parts=new Map();
      function trace(x){
        const i=bit(x,0)?2:1,P=1|(1<<i);
        const r=adaptive&&bit(x,3)?1:0;
        return {P,r,suffix:(255^P)|r};
      }
      for(const x of independent){
        const {P}=trace(x);
        let R=0;
        for(let y=0;y<256;y++) if(!((x^y)&P)) R|=trace(y).r;
        check(R===(adaptive?1:0));
        // On NO use a fixed candidate if possible, recording its endpoint values.
        const [u,v]=edges[0];
        const key=[P,x&P,R,x&R,bit(x,u),bit(x,v)].join("/");
        if(!parts.has(key))parts.set(key,[]);
        parts.get(key).push(x);
      }
      for(const inputs of parts.values()){
        const U=inputs.reduce((a,x)=>a|trace(x).P,0),R=adaptive?1:0;
        for(const x of inputs){
          check(!(trace(x).suffix&U&~R));
          for(const y of inputs){check(!yes((x&U)|(y&~U)));splices++;}
        }
        for(const [u,v] of edges)if(bit(U,u)!==bit(U,v))
          check(inputs.every(x=>!bit(x,u))||inputs.every(x=>!bit(x,v)));
        groups++;
      }
    }
    for(let mask=0;mask<256;mask++){
      const sets=independent.filter(x=>!(x&mask));
      for(let i=0;i<8;i++)if(!bit(mask,i)){
        const deg=edges.filter(a=>a.includes(i)).length;
        check(sets.filter(x=>bit(x,i)).length*(1+2**deg)>=sets.length);conditions++;
      }
    }
    if(e===15&&f===15)for(let a=1;a<255;a++){
      check(edges.some(([u,v])=>bit(a,u)!==bit(a,v)));cuts++;
    }
  }
  console.log({instances,groups,splices,conditions,cuts});
})();
