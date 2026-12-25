"use strict";
// Run with node research/check_choice_walk.js. Small cases only.
function check(b) { if (!b) throw Error("check failed"); }
const bit=(v,j)=>(v>>j)&1;
const pop=x=>{let r=0;for(;x;x&=x-1)r++;return r;};
function permutations(a) {
  return a.length?a.flatMap(i=>permutations(a.filter(j=>j!==i)).map(p=>[i,...p])):[[]];
}
let graphs=0,encoded=0;
for(const n of [1,2,3]) {
  const perms=permutations(Array.from({length:n},(_,i)=>i));
  // States 0 before, 1 chosen, 2 after. Enumerate all legal single lines.
  const lines=[];
  for(let w=0;w<3**n;w++){
    const v=Array.from({length:n},(_,i)=>Math.floor(w/3**i)%3);
    if(v[0]===2||v[n-1]===0)continue;
    if(v.slice(1).every((s,i)=>v[i]===0?s!==2:s===2))lines.push(v);
  }
  check(lines.length===n);
  const choices=Array.from({length:n**n},(_,w)=>
    Array.from({length:n},(_,i)=>lines[Math.floor(w/n**i)%n]));
  const valid=[];
  for(const rows of choices) for(const cols of choices) {
    let mask=0,ok=true;
    for(let i=0;i<n;i++)for(let j=0;j<n;j++){
      if((rows[i][j]===1)!==(cols[j][i]===1))ok=false;
      if(rows[i][j]===1)mask|=1<<(i*n+j);
    }
    if(ok)valid.push(mask);
  }
  for(let x=0;x<2**(n*n);x++){
    const c=valid.filter(mask=>(mask&x)===mask).length;
    check(c===perms.filter(p=>p.every((v,i)=>bit(x,n*i+v))).length);
    graphs++;encoded+=c;
  }
}
// Arbitrary two-by-two masks (possibly wrong) from a signed priority rule.
// Test the negative-leaf substitution on the verifier composed with it.
let erasures=0;
function verification(p,n) {
  const a=bit(p,0)&bit(p,3), na=bit(n,0)|bit(n,3);
  const b=bit(p,1)&bit(p,2)&na, nb=bit(n,1)|bit(n,2)|a;
  return (a&nb&bit(p,0)&bit(p,3))|(b&na&bit(p,1)&bit(p,2));
}
for(let z=0;z<16;z++)for(let x=0;x<16;x++){
  const h=verification(x&~z,z),u=x&~z;
  check(h<=verification(u,15^u));
  if(h)check((x&9)===9||(x&6)===6);
  for(let i=0;i<4;i++)check(h<=verification((x|(1<<i))&~z,z));
  erasures++;
}
// Explicit small-bias walk, GF(8) with X^3+X+1 and 3-bit states.
function mul(a,b) {
  let v=0;
  for(;b;b>>=1){if(b&1)v^=a;a<<=1;if(a&8)a^=11;}
  return v;
}
const dist=Array(8).fill(0);
for(let a=0;a<8;a++)for(let b=0;b<8;b++){
  let x=0,c=a;
  for(let i=0;i<3;i++){x|=(c&1)<<i;c=mul(c,b);}
  dist[x]+=1/64;
}
const bias=Math.max(...Array.from({length:7},(_,i)=>
  Math.abs(dist.reduce((s,v,j)=>s+v*(-1)**pop(j&(i+1)),0))));
check(bias<=2/8);
const sets=Array.from({length:256},(_,i)=>i).filter(i=>pop(i)===2);
const step=v=>v.map((_,i)=>v.reduce((s,a,j)=>s+a*dist[i^j],0));
const proj=(v,b)=>v.map((p,i)=>p*bit(b,i));
let walks=0,max=0;
for(const a of sets)for(const b of sets){
  const v=step(proj(step(proj(Array(8).fill(1/8),a)),b));
  for(const c of sets) {
    const p=proj(v,c).reduce((s,x)=>s+x,0);
    check(p<=0.25*(0.25+bias)**2);max=Math.max(p,max);walks++;
  }
}
console.log({graphs,encoded,erasures,bias,walks,max});
