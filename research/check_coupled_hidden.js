// node check_coupled_hidden.js
// Finite checks for coupled_hidden.md. No claim of exhaustive circuit search.
"use strict";
function assert(ok) { if (!ok) throw new Error("regression failure"); }
const bits=(k)=>Array.from({length:1<<k},(_,i)=>i);
const bit=(n,i)=>(n>>i)&1;
const pop=n=>n?n%2+pop(n>>1):0;
const mux=(s,a,b)=>a^(s&(a^b));
function site01111(s,u,v,w) {return (u&v)^(u&w)^(v&w)^(s&u&v&w);}
for (let t of bits(4)){
  let [x,y,z,w]=bits(2).map(i=>bit(t,i));
  assert(site01111(x,z,mux(x,w,y),mux(z,x,w))===((x&y)^(z&w)));
}
let guardTests=0;
for(let t of bits(5)){
  const [a,b,H,x,y]=Array.from({length:5},(_,i)=>bit(t,i));
  for(let switched of [false,true]){
    let tests=switched?[[1^H,1^x],[1^H,1^y],[H,x&y]]:[[1^H,1]];
    const solutions=tests.map(([p,q])=>[0,1].filter(z=>z===(1^(mux(a,0,z)&mux(b,0,p)&q))).length);
    const good=!(a&&b&&!(H^(switched?x&y:0)));
    assert(solutions.every(v=>v===1)===good);
    guardTests++;
  }
}
// Six active vertices, paired 0/1 and 2/3, ordinary vertices 4 and 5.
let edges=[],edge=Array.from({length:6},()=>Array(6));
for(let i=0;i<6;i++)for(let j=i+1;j<6;j++){
  edge[i][j]=edge[j][i]=1<<edges.length;edges.push([i,j]);
}
const cliques=bits(6).filter(x=>pop(x)===4).map(x=>[x,edges.reduce((m,[i,j])=>m|((bit(x,i)&bit(x,j))*edge[i][j]),0)]);
const solutions=G=>cliques.filter(([x,e])=>(G&e)===e).map(a=>a[0]);
const V=(i,r)=>i<4?i^bit(r,i>>1):i;
const swap=(G,r)=>edges.reduce((m,[i,j])=>m|((G&edge[i][j])?edge[V(i,r)][V(j,r)]:0),0);
const undo=(x,r)=>Array.from({length:6},(_,i)=>bit(x,i)<<V(i,r)).reduce((s,t)=>s|t,0);
function twist(H,a,b){
  for(let j of bits(2)){
    let u=2*(j>>1),w=4+(j&1);
    H^=edge[u][w]*bit(a,j)^edge[u+1][w]*bit(b,j);
  }
  return H;
}
const star=((1<<15)-1)^edge[0][1]^edge[2][3];
let cases=0,yes=0,unique=0;
for(let G of bits(15)){
  let S=solutions(G);
  for(let r of bits(2)){
    let T=solutions(swap(G,r));
    assert(T.length===S.length && T.every(x=>S.includes(undo(x,r))));
    cases++;
  }
}
for(let a of bits(4))for(let b of bits(4)){
  let G=twist(star,a,b),S=solutions(G);
  let eligible=[0,1].every(i=>!(a&(3<<(2*i)))||!(b&(3<<(2*i))));
  assert(eligible===!!S.length);
  if (S.length)yes++;
  if(b===(15^a)&&S.length){assert(S.length===1);unique++;}
  for(let r of bits(2)){
    let mask=(r&1?3:0)|(r&2?12:0),change=(a^b)&mask;
    assert(swap(G,r)===twist(swap(star,r),a^change,b^change));
  }
}
// All local raw assignments and both values of the swap.
for(let n of bits(7)){
  let [x,y,u,v,z,w,r]=Array.from({length:7},(_,i)=>bit(n,i));
  let dx=r&(x^u),dy=r&(y^v),A=(x^dx)&(y^dy),B=(u^dx)&(v^dy);
  assert(A===mux(r,x&y,u&v)&&B===mux(r,u&v,x&y));
  assert(((u&(v^w))^((u^z)&w))===((u&v)^(z&w)));
}
// Test all nonempty affine promises in two controls and every parity of first products.
// Stacked mixed differences on the proof slice must have the claimed rank.
function rank(rows){
  let basis=[],n=0;
  for(let x of rows)while(x){
    let i=31-Math.clz32(x);
    if(basis[i])x^=basis[i];else{basis[i]=x;n++;break;}
  }
  return n;
}
let rankTests=0;
for(let p of bits(4)){
  let R=bits(2).filter(r=>bit(p,r));
  if(![1,2,4].includes(R.length))continue;
  for(let m of bits(4)){
    let I=[0,1].filter(i=>m&(3<<(2*i))),mask=I.reduce((x,i)=>x|(1<<i),0);
    let D=R.map(r=>(r^R[0])&mask);
    let rows=[];
    for(let r of R){
      let row=0;
      for(let t of bits(2)){
        let a=0,b=0;
        for(let i of I){
          let j=2*i+(bit(m,2*i)?0:1);
          a|=((1^bit(r,i))&bit(t,i))<<j;b|=(bit(r,i)&bit(t,i))<<j;
        }
        let Z=swap(twist(star,a,b),r);
        let x=solutions(Z)[0];
        assert(x!==undefined);
        for(let i of [0,1])assert(bit(x,2*i)+bit(x,2*i+1)===1);
        row|=(pop(a&m)%2)<<t;
      }
      rows.push(row);
    }
    assert(rank(rows.map(x=>x^rows[0]))===rank(D));rankTests++;
  }
}
assert(cases===131072&&yes===49&&unique===4&&rankTests===176);
console.log({guardTests,cases,yes,unique,rankTests});
