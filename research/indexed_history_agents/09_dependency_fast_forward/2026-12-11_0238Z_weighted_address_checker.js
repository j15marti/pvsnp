// GF(2) weighted-address prefix sums and nilpotent products. Finite sanity test, not a complexity benchmark.
function checker(){
 let seed=0x82de415b; const rnd=()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed>>>0};const bit=()=>rnd()&1;
 const vec=(n)=>Array.from({length:n},bit);const mat=(n)=>Array.from({length:n},()=>vec(n));const zero=(n)=>Array(n).fill(0);
 const vm=(v,A)=>{const o=zero(A[0].length);for(let i=0;i<v.length;i++)if(v[i])for(let j=0;j<o.length;j++)o[j]^=A[i][j];return o};
 const dot=(a,b)=>a.reduce((s,x,i)=>s^(x&b[i]),0);
 const add=(a,b)=>a.map((x,i)=>x^b[i]);
 const kron=(a,b)=>a.flatMap(x=>b.map(y=>x&y));
 const km=(A,B)=>A.flatMap(a=>B.map(b=>kron(a,b)));
 const block=(A,B)=>A.map(a=>a.concat(zero(B.length))).concat(B.map(b=>zero(A.length).concat(b)));
 const sum=(a,b)=>({l:a.l.concat(b.l),r:a.r.concat(b.r),M:a.M.map((p,i)=>p.map((A,j)=>block(A,b.M[i][j])))});
 const prod=(a,b)=>({l:kron(a.l,b.l),r:kron(a.r,b.r),M:a.M.map((p,i)=>p.map((A,j)=>km(A,b.M[i][j])))});
 const constant=(m,b)=>({l:[b],r:[1],M:Array.from({length:m},()=>[[[1]],[[1]]])});
 const value=(a,t)=>{let v=a.l;for(let i=0;i<a.M.length;i++)v=vm(v,a.M[i][(t>>(a.M.length-1-i))&1]);return dot(v,a.r)};
 const total=(a)=>{let v=a.l;for(let p of a.M)v=vm(v,p[0].map((row,i)=>add(row,p[1][i])));return dot(v,a.r)};
 // State order: equal-so-far, strictly-less. Reject greater prefixes.
 const pref=(a)=>({l:a.l.concat(zero(a.l.length)),r:zero(a.r.length).concat(a.r),M:a.M.map(([A,B])=>{let Z=A.map(row=>zero(row.length)),S=A.map((row,i)=>add(row,B[i]));return [
 A.map((row,i)=>row.concat(Z[i])).concat(Z.map((row,i)=>row.concat(S[i]))),
 B.map((row,i)=>row.concat(A[i])).concat(Z.map((row,i)=>row.concat(S[i])))
 ]})});
 const iszero=(a)=>{let basis=[a.l];for(const p of a.M){let next=[];for(const v of basis)for(const A of p){let z=vm(v,A);for(const b of next){const k=b.indexOf(1);if(z[k])z=add(z,b)}if(z.some(Boolean))next.push(z)}basis=next;}return basis.every(v=>dot(v,a.r)===0)};
 const mul=(A,x)=>A.map(row=>dot(row,x));
 let cases=0,prefixes=0,coeffs=0,zeroTests=0,guardTests=0,errors=0;
 for(let it=0;it<90;it++){
  const m=2+rnd()%4,H=1<<m,D=3,h=3;
  const a={l:vec(2),r:vec(2),M:Array.from({length:m},()=>[mat(2),mat(2)])};
  const f=[sum(constant(m,1),a),a];
  const E=Array.from({length:2},()=>Array.from({length:D},(_,i)=>Array.from({length:D},(_,j)=>i>j?bit():0)));
  const x0=vec(D);
  // Expand length<3 subsequences as weighted address programs.
  const entries=[{a:constant(m,1),v:x0}];
  let layer=entries.slice();
  for(let k=1;k<h;k++){let next=[];for(let e=0;e<2;e++)for(const rec of layer){const raw=prod(f[e],rec.a),p=pref(raw);next.push({a:p,v:mul(E[e],rec.v),end:total(raw)});}entries.push(...next);layer=next;}
  let x=x0.slice();
  for(let t=0;t<H;t++){
   let y=zero(D);for(const rec of entries)if(value(rec.a,t))y=add(y,rec.v);
   prefixes++;if(y.some((v,i)=>v!==x[i]))errors++;
   const e=value(a,t);x=add(x,mul(E[e],x));
  }
  let end=x0.slice();for(const rec of entries.slice(1))if(rec.end)end=add(end,rec.v);
  if(end.some((v,i)=>v!==x[i]))errors++;
  for(const rec of entries){let explicit=0;for(let t=0;t<H;t++)explicit^=value(rec.a,t);coeffs++;if(total(rec.a)!==explicit)errors++;}
  for(let e=0;e<2;e++){let guard=vec(D);let g=constant(m,0);for(const rec of entries)if(dot(guard,rec.v))g=sum(g,rec.a);const violation=prod(f[e],g);let ok=true;
   for(let t=0;t<H;t++)if(value(violation,t))ok=false;
   guardTests++;if(iszero(violation)!==ok)errors++;
  }
  for(const p of [a,prod(f[0],f[1]),sum(sum(f[0],f[1]),constant(m,1))]){zeroTests++;let ok=true;for(let t=0;t<H;t++)if(value(p,t))ok=false;if(iszero(p)!==ok)errors++;}
  cases++;
 }
 return {cases,prefixes,coeffs,zeroTests,guardTests,errors};
}
const result=checker();console.log(JSON.stringify(result));if(result.errors)process.exitCode=1;
