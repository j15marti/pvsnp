"use strict";
// node research/check_edge_repair.js
{
  function assert(ok) { if (!ok) throw Error("check failed"); }
  const ids=n=>Array.from({length:n},(_,i)=>i);
  // Two challenges, three colors and a second part with two choices.
  // Encode adjacency directly. Enumerate all maximum cliques by DFS.
  let graphs=0, edited=0, answers=0;
  for (const x of ids(64)) for(const A of [1,2,3]) for(const B of [1,2,3]) {
    const adj=[];
    function add(n) { return ids(n).map(()=>adj.push(new Set())-1); }
    function join(a,b) { for (const u of a) for (const v of b) if(u!==v) {
      adj[u].add(v); adj[v].add(u);
    }}
    const M=add(7), F=add(3), C=add(3), V=add(2), filters=[A,B];
    join(M,M); join(M,F); join(F,F); join(M,C); join(M,V);
    for(const c of ids(3)) for(const v of ids(2))
      if(x & (1<<(2*c+v))) join([C[c]],[V[v]]);
    for(const i of ids(2)) for(const j of ids(3)) {
      const T=add(3); join(T,T);
      join(T,M.filter(u=>u===0 || Math.floor((u-1)/3)!==i || u===1+3*i+j));
      join(T,[C[j]]); join(T,V.filter((u,v)=>filters[i]&(1<<v)));
    }
    function cliques(k) {
      const out=[];
      function dfs(p,S) {
        if(p.length===k) {out.push(p);return;}
        for(let a=0;a<S.length && p.length+S.length-a>=k;a++)
          dfs(p.concat(S[a]),S.slice(a+1).filter(v=>adj[S[a]].has(v)));
      }
      dfs([],ids(adj.length));return out;
    }
    assert(!cliques(11).length);
    const maxima=cliques(10);
    assert(maxima.some(p=>F.every(u=>p.includes(u))));
    graphs++;
    for(const i of ids(2)) for(const d of ids(3)) {
      // Deleting one edge preserves exactly the old cliques avoiding it.
      const found=maxima.filter(p=>!(p.includes(0)&&p.includes(1+3*i+d)));
      const expected=[];
      for(const j of ids(3)) for(const v of ids(2))
        if(j!==d && (filters[i]&(1<<v)) && (x&(1<<(2*j+v)))) expected.push(2*j+v);
      const actual=found.map(p=>{
        const j=C.findIndex(u=>p.includes(u)),v=V.findIndex(u=>p.includes(u));
        assert(j>=0 && v>=0 && p.includes(0));
        return 2*j+v;
      });
      assert(actual.sort().join()===expected.sort().join());
      edited++;answers+=actual.length;
    }
  }
  // A fixed prediction avoids exactly 2^t of the 3^t forbidden tuples.
  for (let t=1;t<=4;t++) for(let a of ids(3**t)) {
    let hits=0;
    for(let b of ids(3**t))
      if(ids(t).every(i=>Math.floor(a/3**i)%3!==Math.floor(b/3**i)%3)) hits++;
    assert(hits===2**t);
  }
  // Tiny exact version of the high/low branch transfer.
  // Child bit z, two free pins a,b. An affine pin with nonzero slope
  // is split, then an offset-only AND may survive on one branch.
  // g=a*b, h=g*z, k=h*(a^z). On a=0 there is one split,
  // on a=1 split b at h, and k is an offset product.
  let cases=0;
  for(const z of ids(2)) for(const r of ids(2)) {
    const counts=[0,0,0],samples=[];
    for(const a of ids(2)) for(const b of ids(2)) {
      const g=a&b,h=g&z,k=h&(a^z);
      counts[a?1+b:0]++;
      if(a) samples.push([g^r,h,k]);
    }
    assert(counts.join()==="2,1,1");
    for(const b of ids(2)) {
      const h=b?z:0;
      assert(samples[b].join()===[b^r,h,h&(1^z)].join());
    }
    cases++;
  }
  // Exhaust integer masses for conditioning above a 2/3 low-branch bound.
  let mixtures=0;
  for(let l=0;l<=24;l++) for(let u=0;u<=24;u++)
    for(let x=0;3*x<=2*l;x++) for(let y=0;y<=u;y++) {
      if(3*(x+y)<=2*(l+u)) continue;
      assert(u>0 && y*(l+u)>=(x+y)*u);
      mixtures++;
    }
  console.log({graphs,edited,answers,cases,mixtures});
}
