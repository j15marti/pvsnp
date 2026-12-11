/* AFC-1 finite sanity checks. Run with node. Does not implement the asymptotic multitape verifier. */
function run() {
  let seed=0x5eed1234;
  function rnd(n){seed=(Math.imul(1664525,seed)+1013904223)>>>0; return Math.floor((seed/4294967296)*n)}
  function parity(x){let a=0; while(x){a^=1;x&=x-1}return a}
  function row(v,A){let z=0;for(let i=0;i<A.length;i++)if(v>>i&1)z^=A[i];return z}
  function col(A,x){let z=0;for(let i=0;i<A.length;i++)z|=parity(A[i]&x)<<i;return z}
  function mat(D){let A=Array.from({length:D-1},()=>rnd(1<<D));A.push(1<<(D-1));return A}
  function combo(rows,a){let z=0;for(let i=0;i<rows.length;i++)if(a>>i&1)z^=rows[i];return z}
  function coord(rows,v){for(let a=0;a<1<<rows.length;a++)if(combo(rows,a)===v)return a;return -1}
  function prod(a,b,r,c){let z=0;while(b){if(b&1)z^=a;b>>=1;a<<=1;if(a>>r&1)a^=(1<<r)|c}return z}
  function xp(n,r,c){let a=1,b=r===1?c:2;while(n){if(n&1)a=prod(a,b,r,c);b=prod(b,b,r,c);n>>=1}return a}
  function add(S,v){let z=v;for(let k=S.length-1;k>=0;k--)if(z>>k&1){if(S[k])z^=S[k];else {S[k]=z;return true}}return false}
  function affineRank(A){const S=new Array(A.length).fill(0);for(const a of A)add(S,a);return S.filter(Boolean).length}
  let systems=0,decisions=0,krylovChecks=0,lowRank=0,zeroObservable=0,singularSystems=0,transientCases=0,ndSystems=0,ndReject=0,ndAccept=0,closureChecks=0;
  for(let trial=0;trial<1500;trial++){
    const K=1+rnd(8),D=2+rnd(7),g=Array.from({length:K},()=>rnd(K)),A=Array.from({length:K},()=>mat(D)),L=Array.from({length:K},()=>rnd(1<<D)),u0=rnd(K),x0=(1<<(D-1))|rnd(1<<(D-1));
    const seen=new Map(),seq=[];let u=u0;
    while(!seen.has(u)){seen.set(u,seq.length);seq.push(u);u=g[u]}
    const tau=seen.get(u),p=seq.length-tau;
    let xTau=x0;for(let k=0;k<tau;k++)xTau=col(A[seq[k]],xTau);
    systems++;if(A.some(a=>affineRank(a)<D))singularSystems++;
    for(const H of [0,1,2,3,4,5,6,7,8,9,10,17,31,64,127,256,1023]){
      let v=x0,q=u0;
      for(let t=0;t<H;t++){v=col(A[q],v);q=g[q]}
      const expected=parity(L[q]&v);
      let got;
      if(H<tau){let z=x0;for(let t=0;t<H;t++)z=col(A[seq[t]],z);got=parity(L[seq[H]]&z);transientCases++}
      else{
        const n=Math.floor((H-tau)/p),j=(H-tau)%p;
        let lam=L[seq[tau+j]];
        for(let k=j-1;k>=0;k--)lam=row(lam,A[seq[tau+k]]);
        const cycle=v=>{for(let k=p-1;k>=0;k--)v=row(v,A[seq[tau+k]]);return v};
        let rows=[],cur=lam,c;
        if(lam===0){rows=[0];c=0;zeroObservable++}
        else {while((c=coord(rows,cur))<0){rows.push(cur);cur=cycle(cur)}}
        const r=rows.length;
        if(r<D)lowRank++;
        for(let i=0;i<r;i++){
          let target=i+1<r?rows[i+1]:combo(rows,c);
          if(cycle(rows[i])!==target)throw Error("closure");
          krylovChecks++;
        }
        got=parity(combo(rows,xp(n,r,c))&xTau);
      }
      if(got!==expected)throw Error("terminal");
      decisions++;
    }
  }
  for(let trial=0;trial<2500;trial++){
    const K=1+rnd(4),D=2+rnd(5),edges=Array.from({length:K},()=>Array.from({length:1+rnd(3)},()=>({to:rnd(K),A:mat(D)}))),L=Array.from({length:K},()=>rnd(1<<D)),u0=rnd(K),x0=(1<<(D-1))|rnd(1<<(D-1));
    // An explicit-state BFS computes the first accepting path, if any.
    const queue=[[u0,x0,0]],seen=new Set([u0+":"+x0]);let first=null;
    for(let i=0;i<queue.length;i++){
      const [q,x,t]=queue[i];
      if(parity(L[q]&x)){first=t;break}
      for(const e of edges[q]){const y=col(e.A,x),key=e.to+":"+y;if(!seen.has(key)){seen.add(key);queue.push([e.to,y,t+1])}}
    }
    const S=Array.from({length:K},()=>new Array(D).fill(0));for(let q=0;q<K;q++)add(S[q],L[q]);
    let changed=true;while(changed){changed=false;for(let q=0;q<K;q++)for(const e of edges[q])for(const v of S[e.to].slice())if(v&&add(S[q],row(v,e.A)))changed=true}
    const rows=S.map(s=>s.filter(Boolean));
    for(let q=0;q<K;q++){if(coord(rows[q],L[q])<0)throw Error("output closure");
      for(const e of edges[q])for(const v of rows[e.to]){if(coord(rows[q],row(v,e.A))<0)throw Error("edge closure");closureChecks++}}
    const reject=rows[u0].every(v=>!parity(v&x0));
    if(reject!==(first===null))throw Error("branch result");
    if(first!==null&&first>K*D-1)throw Error("short witness");
    ndSystems++;if(reject)ndReject++;else ndAccept++;
  }
  return {systems,decisions,krylovChecks,lowRank,zeroObservable,singularSystems,transientCases,ndSystems,ndReject,ndAccept,closureChecks,discrepancies:0}
}
console.log(JSON.stringify(run(),null,2));
