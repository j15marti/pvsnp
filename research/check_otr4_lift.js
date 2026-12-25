// Node.js, no dependencies. Finite tests accompanying the symbolic proof.
"use strict";
function assert(b) {if (!b) throw Error("check failed");}
function parity(x){let p=0;while(x){p^=1;x&=x-1;}return p;}
function span(rows) {
  let s=[0];
  for(const r of rows) s=s.concat(s.map(v=>v^r));
  return s;
}
function rank(rows){return Math.log2(new Set(span(rows)).size);}
function *spaces(n,d){
  for(let m=0;m<1<<n;m++){
    const B=[],F=[];
    for(let i=0;i<n;i++) if((m>>i)&1) {
      for(let j=i+1;j<n;j++) if(!((m>>j)&1)) F.push([B.length,j]);
      B.push(1<<i);
    }
    if(B.length!==d)continue;
    for(let k=0;k<1<<F.length;k++){
      const b=B.slice();
      F.forEach(([i,j],p)=>{if((k>>p)&1)b[i]|=1<<j;});
      yield b;
    }
  }
}
function quotient(g){
  // e=2, m=3, t=4. Use symmetry to fix the first three pivots.
  let tested=0,tight=0,viable=0;
  for(const D of spaces(2*g,4)){
    tested++;
    const S=span(D);
    const Q=Array.from({length:g},(_,i)=>[1,2,3].map(c=>Math.min(...S.map(x=>x^(c<<(2*i))))));
    const piv=Q.slice(0,3), outside=Q.slice(3).flat();
    const B=piv.filter(row=>row.filter(c=>!c).length===1);
    const A=piv.filter(row=>row.every(Boolean));
    if(B.length!==2||A.some(row=>row.some(c=>!outside.includes(c))))continue;
    tight++;
    const b=B.map(row=>row.find(Boolean));
    assert(rank([...outside,...b])===2*(g-3)+2);
    assert(b.every(c=>Q.flat().filter(x=>x===c).length===2));
    // U3763 specialization and the independent A contribution imply A is empty.
    if(A.length)continue;
    viable++;
    assert(piv.filter(row=>row.every(x=>!x)).length===1);
  }
  return [tested,tight,viable];
}
function sections(){
  // Use normalized visible coordinates (a,b,c,d). Enumerate all invertible
  // old coordinate lists whose two pair products sum to ab+cd modulo affine.
  const table=Array.from({length:16},(_,x)=>x);
  const fn=a=>table.reduce((v,x)=>v|(parity(x&a)<<x),0);
  const aff=new Set(table.flatMap(a=>[fn(a),65535^fn(a)]));
  const P=fn(1)&fn(2), Q=fn(4)&fn(8);
  let total=0,mixed=0;
  for(let a=1;a<16;a++)for(let b=1;b<16;b++)for(let c=1;c<16;c++)for(let d=1;d<16;d++){
    if(rank([a,b,c,d])!==4)continue;
    const R=fn(a)&fn(b),T=fn(c)&fn(d);
    if(!aff.has(R^T^P^Q))continue;
    total++;
    if([0,P,Q,P^Q].some(x=>aff.has(x^R)))continue;
    mixed++;
    const cross=(F,i,j)=>parity(F&(1|(1<<i)|(1<<j)|(1<<(i|j))));
    assert([1,2].some(i=>[4,8].some(j=>cross(R,i,j)&&cross(T,i,j)&&!cross(P,i,j)&&!cross(Q,i,j))));
  }
  return [total,mixed];
}
function lift(){
  // Independent private slopes u,v. Test all Boolean shifts on three base bits,
  // allowing constant first derivatives of the affine output correction.
  let accepted=0;
  for(let A=0;A<256;A++)for(let B=0;B<256;B++){
    const coeff=(u,v,t)=>((u^((A>>t)&1))&(v^((B>>t)&1)))^(u&v);
    const du=t=>coeff(1,0,t)^coeff(0,0,t), dv=t=>coeff(0,1,t)^coeff(0,0,t);
    if(!Array.from({length:8},(_,i)=>i).every(i=>du(i)===du(0)&&dv(i)===dv(0)))continue;
    accepted++;
    assert((A===0||A===255)&&(B===0||B===255));
  }
  return accepted;
}
for(const g of [3,4])console.log("triples, quotients, tight patterns, after A exclusion",g,...quotient(g));
console.log("block changes, mixed cases",...sections());
console.log("constant derivative pairs among 65536",lift());

// For two wholly private triples, any projection leaving no C-only
// class with odd multiplicity in one triple in a budget with one extra gate must kill one column in each triple.
// Additional outside column space has dimension two in the e=3 test.
function oneSpare(){
  let count=0,pass=0;
  for(let t=0;t<=2;t++) for(const D of spaces(6,t)){
    count++;
    const S=span(D), proj=c=>Math.min(...S.map(v=>v^c));
    const outs=[16,32].map(proj);
    const rows=[[1,2,3],[4,8,12]].map(a=>a.map(proj));
    if(rows.some(row=>row.some(c=>c&&!outs.includes(c)&&row.filter(x=>x===c).length%2)))continue;
    pass++;
    assert(t===2&&rows.every(r=>r.filter(x=>!x).length===1));
    assert(rank([...outs,...rows.map(r=>r.find(Boolean))])===4);
  }
  return [count,pass];
}
// H times an affine vector L of linear rank 3 or 4. In coordinates with
// three independent components x,y,z, all affine scalar factors must be
// constant away from their common zero. Test quadratic H on four variables.
function multiplier(){
  const table=Array.from({length:16},(_,x)=>x);
  const bits=[1,2,4,8].map(a=>table.reduce((v,x)=>v|(parity(x&a)<<x),0));
  const terms=[65535,...bits];
  bits.forEach((x,i)=>bits.slice(0,i).forEach(y=>terms.push(x&y)));
  const A=new Set(span(terms.slice(0,5)));
  let pass=0;
  for(const H of span(terms)){
    if(!bits.slice(0,3).every(x=>A.has(H&x)))continue;
    pass++;
    assert(H===0||H===65535);
  }
  let patterns=0;
  for(let mask=0;mask<64;mask++)for(let d=0;d<16;d++){
    const active=[1,2,3,4,8,12].filter((c,i)=>mask>>i&1);
    if(rank(active.concat([d]))===4){patterns++;assert(rank(active)>=3);}
  }
  return [pass,patterns];
}
console.log("second projections, possible patterns",...oneSpare());
console.log("quadratic H passing, spanning active patterns",...multiplier());