"use strict";
// Run with node research/check_selection_chains.js. Tiny exact checks only.
function check(x){if(!x)throw Error("check failed");}
function pop(v){let a=0;for(;v;v&=v-1)a++;return a;}
function permutations(v){
  if(!v.length)return [[]];
  return v.flatMap(x=>permutations(v.filter(y=>x!==y)).map(p=>[x,...p]));
}
function faceTest(n){
  const perms=permutations([...Array(n).keys()]).map(p=>p.reduce((a,x,i)=>a|(1<<(n*i+x)),0));
  const dims=new Map(),masks=new Map();
  for(let x=0;x<2**(n*n);x++){
    const pm=perms.filter(p=>(p&x)===p);
    if(!pm.length)continue;
    const y=pm.reduce((a,p)=>a|p);
    if(dims.has(y))continue;
    const root=Array.from({length:2*n},(_,i)=>i);
    function get(i){return root[i]===i?i:get(root[i]);}
    for(let j=0;j<n*n;j++)if(y&(1<<j))root[get(Math.floor(j/n))]=get(n+j%n);
    const dim=pop(y)-2*n+new Set(root.map((_,i)=>get(i))).size;
    dims.set(y,dim);masks.set(y,pm);
  }
  let choices=0;
  for(const [y,pm] of masks){
    const d=dims.get(y);
    if(!d){check(pm.length===1);continue;}
    for(const p of pm){
      let best=-1;
      for(let z=p;z;z&=z-1) {
        const e=z&-z;
        const smaller=pm.filter(w=>!(w&e)).reduce((a,w)=>a|w,0);
        if(smaller){check(dims.get(smaller)<d);best=Math.max(best,dims.get(smaller));}
      }
      check(best===d-1);choices++;
    }
  }
  check(dims.get(2**(n*n)-1)===(n-1)**2);
  return [n,dims.size,choices];
}
function chains(n){
  const L=Math.floor(n/2),facts=permutations([...Array(n).keys()]);
  const histories=[];
  for(const p of facts)for(const order of facts){
    let x=p.reduce((a,j,i)=>a|(1<<(i*n+j)),0);
    const h=[x];
    for(let k=0;k<L;k++){
      const i=order[2*k],j=order[2*k+1];
      x|=(1<<(i*n+p[j]))|(1<<(j*n+p[i]));h.push(x);
    }
    histories.push(h);
  }
  // For each current state count the earlier states carrying each possible final matching.
  const pm=facts.map(p=>p.reduce((a,j,i)=>a|(1<<(i*n+j)),0));
  let reversals=0;
  for(let j=0;j<=L;j++){
    const byState=new Map();
    for(const h of histories){
      if(!byState.has(h[j]))byState.set(h[j],[]);
      byState.get(h[j]).push(h);
    }
    for(const [x,hs] of byState)for(const p of pm)if((x&p)===p)
      for(let i=0;i<=j;i++){
        check(hs.filter(h=>(h[i]&p)===p).length*2**(j-i)===hs.length);reversals++;
      }
  }
  // Copying all edges succeeds at level zero and fails after one pair opens.
  // Test the last-success inequality on deterministic selectors and erroneous candidates.
  let trials=0;
  for(let mode=0;mode<16;mode++){
    function candidate(x) {
      const choices=pm.filter(p=>(p&x)===p);
      if(mode===0)return x;
      if(mode===1)return choices[0];
      if(mode===2)return choices[choices.length-1];
      return ((x+mode)%5===0)?x:choices[((x*mode)>>>2)%choices.length];
    }
    let count=0;
    for(const h of histories){
      const y=h.map(candidate);
      let last=L;while(last>=0&&!pm.includes(y[last]))last--;
      if(last<0)continue;
      for(let i=0;i<=last;i++)
        if(pm.includes(y[i])&&y.slice(i,last+1).every(v=>(v&y[i])===y[i]))count++;
    }
    check(count<2*histories.length);trials++;
  }
  return [histories.length,reversals,trials];
}
function inversionTest(){
  let tests=0;
  for(let r=1;r<=10;r++)for(let weight=1;weight<=2**r;weight++){
    const T=weight-1;
    let complement=0;
    for(let j=r-1;j>=0;j--){
      const test=T+complement>=2**r-2**j;
      if(!test)complement+=2**j;
    }
    check(complement===2**r-1-T);
    for(const bit of [0,1])check((weight-bit>=T+1)===(bit===0));
    tests++;
  }
  return tests;
}
console.log({inversions:inversionTest(),faces:[1,2,3,4].map(faceTest),chain:chains(4)});
