// Run with node research/check_path_cuts.js
// Finite local checks of the proof mechanisms. Toy parameters only.
"use strict";
function check(b){if(!b)throw Error("check failed");}
const counts={differences:0,agreement:0,supports:0,graphs:0,cuts:0,compressed:0,phase:0};
let seed=3792;
function rnd(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n;}
function bits(v){let s=0;while(v){s++;v&=v-1;}return s;}
function mul(a,b){ // GF(16), x^4+x+1
  let c=0;
  while(b){if(b&1)c^=a;b>>=1;a<<=1;if(a&16)a^=19;}
  return c;
}
function power(x,d){let a=1;for(let i=1;i<2**d;i++)a=mul(a,x);return a;}
function degree(values){
  const v=values.slice();
  for(let h=1;h<v.length;h*=2)for(let x=0;x<v.length;x++)if(x&h)v[x]^=v[x^h];
  let d=-1;for(let i=0;i<v.length;i++)if(v[i])d=Math.max(d,bits(i));
  return d;
}
for(let d=2;d<=4;d++){
  const F=Array.from({length:16},(_,x)=>power(x,d));
  function visit(span,vals,r){
    if(r){
      const freq=Array(16).fill(0);for(const v of vals)freq[v]++;
      if(r<d)check(Math.max(...freq)<=2**d-2**r);
      else check(vals[0]!==0&&freq[vals[0]]===16);
      counts.differences++;
    }
    if(r===d)return;
    for(let a=1;a<16;a++)if(!span.includes(a))
      visit(span.concat(span.map(b=>a^b)),vals.map((v,x)=>v^vals[x^a]),r+1);
  }
  visit([0],F,0);
  // Every nonzero indicator on four bits with degree below floor(4/d).
  // On each such support the product with F has full expected degree.
  for(let q=1;q<65536;q++){
    const a=F.map((_,i)=>(q>>i)&1),e=degree(a);
    if(e>=Math.floor(4/d))continue;
    for(let shift=0;shift<16;shift++){
      check(degree(a.map((v,i)=>v?F[i^shift]:0))===e+d);
      counts.supports++;
    }
  }
  for(let r=1;r<d;r++)for(let trial=0;trial<600;trial++){
    const span=[0];while(span.length<8){
      const h=rnd(16);if(!span.includes(h))span.push(...span.map(x=>x^h));
    }
    if(rnd(2))span.push(...span.map(x=>x^Array.from({length:16},(_,i)=>i).find(b=>!span.includes(b))));
    const b=rnd(16),coeff=span.map((_,i)=>bits(i)<=r?rnd(16):0);
    let match=0;
    span.forEach((x,i)=>{
      let y=0;coeff.forEach((c,k)=>{if((k&i)===k)y^=c;});
      match+=Number(y===F[x^b]);
    });
    check((match/span.length)**(2**r)<=(2**d-1)/span.length);
    counts.agreement++;
  }
}
// Two varying units x and y, XOR truth-table constraints on z, and a decoding clause.
// Enumerate all cliques that can reach half size by enumerating transversal choices.
let old=[];
for(let xy=0;xy<4;xy++){
  const clauses=[[xy&1?1:-1],[xy&2?2:-2],[1,2,-3],[1,-2,3],[-1,2,3],[-1,-2,-3],[3,-3]];
  const a=clauses.flatMap((c,i)=>c.map(l=>[i,l]));
  const m=clauses.length,v=a.length,n=2*(m+v);
  const graph=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>
    Number(i!==j&&i<2*v&&j<2*v&&(i>=v||j>=v||(a[i][0]!==a[j][0]&&a[i][1]!==-a[j][1])))));
  old.push(graph.flat());
  let good=0;
  function visit(chosen){
    if(chosen.length===m){
      check(chosen.length+v===n/2);
      check(Number(a[chosen[m-1]][1]===3)===(bits(xy)%2));good++;return;
    }
    for(let i=0;i<v;i++)if(a[i][0]===chosen.length&&chosen.every(j=>graph[i][j]))visit([...chosen,i]);
  }
  visit([]);check(good>0);counts.graphs++;
}
for(let i=0;i<old[0].length;i++)check((old[0][i]^old[1][i]^old[2][i]^old[3][i])===0);
// For a circuit on four pins, linearize the prefix product via an affine split
// on x0, then substitute products in topological order. Free bits x1,x2,x3.
// g=a*b, h=(g+e)*c, k=g+h+x1 (an AND with 1), m=k*(a+f), output=g+m+k+l.
// Cut g,h,k. k is dependent, so use two pivots. All quantities below are bits.
function chi(b){return 1-2*b;}
function gauss(vals){
  let v=vals.slice(),scale=1;
  while(v.length>1){
    let p=0,q=0;
    for(let i=1;i<v.length&&!p;i*=2)for(let j=2*i;j<v.length;j*=2)
      if(v[0]^v[i]^v[j]^v[i+j]){p=i;q=j;break;}
    if(!p)break;
    const u=[];
    for(let i=0;i<v.length;i++)if(!(i&(p|q))){
      const c=v[i],a=v[i|p]^c,b=v[i|q]^c;
      u.push(c^(a&b));
    }
    v=u;scale*=2;
  }
  return v.every(x=>x===v[0])?scale*v.length*chi(v[0]):0;
}
for(let z=0;z<2;z++)for(let trial=0;trial<40;trial++){
  let forms=Array.from({length:6},()=>rnd(32));
  const rows=[];let target=0;
  for(let x=0;x<8;x++){
    const inputs=16|(x<<1)|(z&(x&1));
    const [a,b,c,e,f,l]=forms.map(y=>bits(y&inputs)%2);
    const g=a&b,h=(g^e)&c,k=g^h^(x&1),out=g^(k&(a^f))^k^l;
    target+=out;let passes=0;
    for(let guess=0;guess<4;guess++){
      const u=guess&1,w=guess>>1,kk=u^w^(x&1),ans=u^(kk&(a^f))^kk^l;
      if(u===(a&b)&&w===((u^e)&c)){
        check(kk===k&&ans===out);passes++;
      }
      rows[x+8*guess]=[[u,a,b],[w,u^e,c],ans];
      counts.cuts++;
    }
    check(passes===1);counts.compressed++;
  }
  // Each pivot has weights 2,1,1,1,-1 over denominator four.
  const weights=[2,1,1,1,-1],phase=(i,[v,a,b])=>[0,v,v^a,v^b,v^a^b][i];
  let total=0;
  for(let i=0;i<5;i++)for(let j=0;j<5;j++)for(let b=0;b<2;b++){
    const v=rows.map(([u,w,y])=>phase(i,u)^phase(j,w)^(b&y));
    check(degree(v)<=2);
    let sum=gauss(v);check(sum===v.reduce((a,x)=>a+chi(x),0));
    total+=weights[i]*weights[j]*chi(b)*sum;counts.phase++;
  }
  check(total===32*target);
}
console.log(counts);
