// node research/check_otr5.js
"use strict";
(()=>{
const ok=x=>{if(!x)throw Error("check failed")};
const flip=s=>[...s].map(c=>1-c).join("");
const E=s=>[...s].map(c=>c==="0"?"10":"01").join("");
let windows=0,tests=0;
function count(P,x,R){
 const k=R.length,b=(k-12)/2,read=(p,n)=>Array.from({length:n},(_,i)=>P[(p+i+P.length)%P.length]).join("");
 const addr=p=>parseInt([...read(p,2*(b+2))].filter((_,i)=>i%2).join(""),2);
 const all=[];
 for(let p=0;p<=P.length-5;p++){
   windows++;let q=p+5+k;
   all.push({p,I:read(p-k,k),O:flip(read(p+5,k)),w:read(p,5),z:+read(q+1,1),a:addr(q+2),c:addr(q+2+2*(b+2))});
 }
 function visit(A,label,last){
  if(A.length===x){
    let v=[0,...A.map(y=>y.z),0];
    return +A.every(({p,w,z,a,c},i)=>{
      function arg(t){let d=t%2**b;return [v[d%(x+1)],+read(p-1-d,1),+read(p+5+d,1),v[i+2]][t>>b]}
      return z===(+w[2*arg(a)+arg(c)]^(+w[4]&v[i+2]));
    });
  }
  let n=0;for(let y of all)if(y.p>last&&y.I===label)n+=visit([...A,y],y.O,y.p);return n;
 }
 return visit([],R,-1);
}
ok(count("01".repeat(40),2,"01".repeat(8))===703);
for(let a=1;a<=2;a++)for(let c=1;c<=2;c++)for(let d=1;d<=3;d++)for(let e=1;e<=3;e++)for(let pad=0;pad<=3;pad++){
 const bin=i=>i.toString(2).padStart(3,"0"),C=i=>"0"+"1".repeat(10)+"0"+E(bin(i));
 let P="";
 for(let i=1;i<=5;i++){
  let [u,v]=[[0,0],[0,0],[a,c],[d,e],[4,0]][i-1];
  for(let z of i===5?[0]:[0,1]){
    let W=i===5?"11000":i>2?"11100":z?"11110":"00000";
    P+=C(i)+W+flip(C(i%5+1))+"0"+z+E("00"+bin(u))+E("00"+bin(v))+"01".repeat(1+pad);
  }
 }
 let n=0;for(let j=0;j<4;j++){let v=[0,j&1,j>>1];v.push(1-v[a]*v[c]);n+=1-v[d]*v[e]}
 ok(count(P,5,C(1))===n);tests++;
}
let sparseTests=0;
for(let signs=0;signs<64;signs++){
 const x=7,b=3,bin=i=>i.toString(2).padStart(b,"0"),C=i=>"0"+"1".repeat(10)+"0"+E(bin(i));
 let P="";
 function add(i,W,z,a,c){
   P+=C(i)+W+flip(C(i%x+1))+"0"+z+E("00"+bin(a))+E("00"+bin(c))+"01";
 }
 for(let i=1;i<=3;i++) for(let z=0;z<=1;z++)add(i,z?"11110":"00000",z,0,0);
 const neg=i=>signs>>i&1,table=(a,c)=>[0,1,2,3].map(t=>((t>>1)^a)|((t&1)^c)).join("")+"0";
 for(let j=0;j<2;j++){
  let i=4+2*j,t=3*j;
  for(let z=0;z<=1;z++)add(i,table(neg(t),neg(t+1)),z,1,2);
  add(i+1,table(0,neg(t+2)),1,i,3);
 }
 P+="01".repeat(x*x);
 let solutions=0;
 for(let y=0;y<8;y++)solutions+=Number(y!==(signs&7)&&y!==(signs>>3));
 ok(count(P,x,C(1))===solutions);sparseTests++;
}
// Unguarded infix reduction with repeated literals and w=8.
const lit=s=>"00000"+s+"00".repeat(7)+"01"+"00000";
const clause=s=>Array(3).fill(lit(s)).join("11000");
const raw=(clause("01000")+"11111"+clause("01001")).padEnd(256,"0");
const starts=[5,31,41,67,77,106,113,139,149,175,185];
ok(starts.map(p=>raw.slice(p,p+5)).join(" ")==="01000 11000 01000 11000 01000 11000 01001 11000 01001 11000 01001");
let edgeTests=0;
for(let mask=0;mask<16;mask++)for(let pins=0;pins<16;pins++){
 const C=i=>"0"+"1".repeat(10)+"0"+E(i.toString(2).padStart(3,"0"));
 let P="",expected=0;
 function add(i,W,z,u,v){
  P+=C(i)+W+flip(C(i%5+1))+"0"+z+E("00"+u.toString(2).padStart(3,"0"))+E("00"+v.toString(2).padStart(3,"0"))+"01";
 }
 for(let i=1;i<=4;i++)add(i,"00110",pins>>(i-1)&1,i,0);
 for(let j=0;j<4;j++)if(mask>>j&1){
  let u=1+(j>>1),v=3+(j&1);add(5,"00010",1,u,v);
  expected+=(pins>>(u-1))&(pins>>(v-1))&1;
 }
 for(let pad of ["","01".repeat(25)]){ok(count(P+pad,5,C(1))===expected);edgeTests++}
}
console.log({tests,windows,sparseTests,edgeTests});
})();
