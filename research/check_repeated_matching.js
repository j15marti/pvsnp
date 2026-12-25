// node research/check_repeated_matching.js
"use strict";
(() => {
  const check = v => { if (!v) throw Error("failed invariant"); };
  let pairs=0, completions=0, shifts=0, telescopes=0, faces=0;
  function maximum(n,x) {
    let best=[];
    function visit(i,used,edges) {
      if(i===n) { if(edges.length>best.length) best=edges; return; }
      visit(i+1,used,edges);
      for(let j=0;j<n;j++) if(!(used>>j&1) && (x>>(i*n+j)&1))
        visit(i+1,used|(1<<j),edges.concat([[i,j]]));
    }
    visit(0,0,[]);
    return best;
  }
  for(let n=1;n<=3;n++) {
    const all=Array.from({length:1<<(n*n)},(_,x)=>maximum(n,x));
    for(let x=0;x<all.length;x++) {
      const free=k=>Array.from({length:n},(_,i)=>i).filter(i=>!all[x].some(e=>e[k]===i));
      let u=free(0),v=free(1),m=u.length;
      for(let y=0;y<(1<<(m*m));y++) {
        let z=x;
        for(let i=0;i<m;i++) for(let j=0;j<m;j++) if(y>>(i*m+j)&1) {
          let b=1<<(u[i]*n+v[j]); check(!(x&b)); z|=b;
        }
        let b=maximum(m,y).length;
        check(all[z].length===all[x].length+b); ++pairs;
        if(b===m) { check(all[z].length===n); ++completions; }
      }
    }
  }
  for(let h=2;h<=5;h++) for(let j=1;j<=h;j++)
    for(let a=0;a<4;a++) for(let b=a;b<4;b++)
      for(let u=0;u<1<<h;u++) for(let v=0;v<1<<h;v++) {
        if(a===b && (u&~v)) continue;
        const inc=b+Number(!!(v&((1<<j)-1)))-a-Number(!!(u&((1<<(j-1))-1)));
        check(inc>=0 && (v!==(1<<(j-1)) || inc>=1)); ++shifts;
      }
  // Three sweeps of two labels. Allow arbitrary marker resets at new transcripts.
  function walk(step,a,x,c) {
    if(step===6) { check(c<=a+3); ++telescopes; return; }
    const j=step%2;
    for(let b=a;b<=2;b++) for(let y=0;y<4;y++) {
      if(a===b && (x&~y)) continue;
      const delta=b+Number(!!(y&((2<<j)-1)))-a-Number(!!(x&((1<<j)-1)));
      walk(step+1,b,y,c+Number(delta>0));
    }
  }
  for(let x=0;x<4;x++) walk(0,0,x,0);
  // Two side-two blocks give four disjoint permutation vertices.
  // Every subset is realizable by taking its edge union.
  for(let set=1;set<16;set++) {
    let x=0; for(let j=0;j<4;j++) if(set>>j&1) x|=(j%2?6:9)<<(4*(j>>1));
    for(let j=0;j<4;j++) {
      let mask=(j%2?6:9)<<(4*(j>>1));
      check(((x&mask)===mask)===!!(set>>j&1)); ++faces;
    }
  }
  console.log({pairs,completions,shifts,telescopes,faces});
})();