// MAZE2-RAP-1 finite reference checker; node <file>
// Tests guarded-DAG semantics and exact longest-common-prefix batch minimax.
function lcp(x,s,b){let k=0;while(k<b&&((x>>(b-1-k))&1)===((s>>(b-1-k))&1))k++;return k}
function unit(i,t,a,c){let out=[];for(let p of [0,1])for(let q of [0,1])out.push([[i,t],[a,p],[c,q]]);return out}
function parity(b,t){let F=[];for(let p=0;p<2;p++)for(let q=0;q<2;q++)for(let r=0;r<2;r++)if((p^q^r)!==t)F.push([[b,1-p],[b+1,1-q],[b+2,1-r]]);return F}
function formula(b,s,y){let F=[];for(let i=0;i<b;i++)F.push(...unit(i,(s>>(b-1-i))&1,b+1,b+2));F.push(...parity(b,0),...parity(b,y?0:1));return F}
// Each clause: tests a1,a2,a3; gated edges to two binary merge vertices;
// ordinary bypass to next test or failure. Build reverse-topological recurrence.
function guarded(F,x){
 let R=true;
 for(let i=F.length-1;i>=0;i--){
   let m2=R,m1=m2,a=false;
   for(let j=2;j>=0;j--){let [v,t]=F[i][j];a=a||(((x>>v)&1)===t&&(j===2?m2:m1))}
   R=a;
 }return R
}
function observedBlocks(F,x){
 let o=[];
 for(let i=0;i<F.length;i++){
  let pass=false;
  for(let [v,t] of F[i]){let open=((x>>v)&1)===t;o.push([i,v,t,open]);if(open){pass=true;break}}
  if(!pass)return JSON.stringify(o);
 }return JSON.stringify(o.concat(['exit']))
}
let assignments=0,tracePairs=0,subsets=0,roundChecks=0;
for(let b=1;b<=5;b++){
 let n=1<<b;
 for(let s=0;s<n;s++)for(let w=0;w<n;w++)for(let z=0;z<2;z++)for(let a=0;a<4;a++){
  let x=z<<b|a<<(b+1);
  for(let i=0;i<b;i++)x|=((w>>(b-1-i))&1)<<i;
  for(let y of [0,1]){
   if(guarded(formula(b,s,y),x)!==Boolean(y&&w===s&&!(z^(a&1)^(a>>1))))throw Error('guard');
   assignments++;
  }
  if(w!==s){if(observedBlocks(formula(b,s,0),x)!==observedBlocks(formula(b,s,1),x))throw Error('trace');tracePairs++}
 }
 // Verify all secrets sharing a non-hit LCP have identical first-open traces
 // (both class bits), for fixed word and auxiliary assignment zero.
 for(let w=0;w<n;w++){
   let seen=new Map();let x=0;for(let i=0;i<b;i++)x|=((w>>(b-1-i))&1)<<i;
   for(let s=0;s<n;s++)if(s!==w)for(let y of [0,1]){
    let k=lcp(w,s,b),o=observedBlocks(formula(b,s,y),x);
    if(seen.has(k)&&seen.get(k)!==o)throw Error('LCP sufficiency');
    seen.set(k,o);tracePairs++;
   }
 }
}
for(let b=1;b<=4;b++){
 let n=1<<b,best=Array(n+1).fill(Infinity);
 for(let mask=1;mask<1<<n;mask++){
  let Q=[];for(let w=0;w<n;w++)if(mask>>w&1)Q.push(w);
  let buckets=new Map();
  for(let s=0;s<n;s++)if(!(mask>>s&1)){
   let o=Q.map(w=>lcp(w,s,b)).join(',');
   buckets.set(o,(buckets.get(o)||0)+1)
  }
  let worst=Math.max(0,...buckets.values());
  best[Q.length]=Math.min(best[Q.length],worst);subsets++;
 }
 for(let q=1;q<=n;q++){
   let k=Math.floor(Math.log2(q)),expected=q>=n?0:2**(b-k-1);
   if(best[q]!==expected)throw Error('batch minimax');
   roundChecks++;
 }
}
let totals=0,polarity=0;
function count(F,b){let C=Array(2*(b+3)).fill(0);for(let c of F)for(let [v,t] of c)C[2*v+t]++;return C.join(',')}
for(let b=1;b<=8;b++)for(let s=0;s<2**b;s++){if(count(formula(b,s,0),b)!==count(formula(b,s,1),b))throw Error('polarity');polarity++}
let memo=new Map();
function opt(b,r){
 if(!r)return Infinity;
 let key=b+','+r;if(memo.has(key))return memo.get(key);
 let val=2**b;
 for(let k=0;k<b;k++)val=Math.min(val,2**k+opt(b-k-1,r-1));
 memo.set(key,val);return val
}
for(let b=0;b<=24;b++)for(let r=1;r<=26;r++){
 let R=Math.min(r,b+1),B=b-R+1,k=Math.floor(B/R),t=B%R;
 if(opt(b,r)!==(R-t)*2**k+t*2**(k+1))throw Error('total optimum');totals++;
}
console.log(JSON.stringify({assignments,tracePairs,subsets,roundChecks,totals,polarity,discrepancies:0}));
