// PALC-1 finite controls. Run with Node.js. No native PACD interpreter or SAT emitter.
function run(){
 let seed=20261211;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
 const val=(p,x)=>p.reduce((v,m)=>v^Number((x&m)===m),0);
 function dyad(lo,hi){let out=[];while(lo<hi){let s=1n;while(lo%(2n*s)===0n&&lo+2n*s<=hi)s*=2n;out.push([lo,s]);lo+=s}return out}
 function eq(p,q,lo,hi,D){let probes=0;for(let [base,s] of dyad(lo,hi)){let k=0;while((1n<<BigInt(k))<s)k++;let good=true;
 function rec(start,mask,left){probes++;if(val(p,base|mask)!==val(q,base|mask))good=false;if(left)for(let i=start;i<k&&good;i++)rec(i+1,mask|(1n<<BigInt(i)),left-1)}
 rec(0,0n,D);if(!good)return [false,probes]}return [true,probes]}
 function poly(k,D){let p=[];for(let m=0;m<1<<k;m++){let w=m.toString(2).replace(/0/g,"").length;if(w<=D&&rnd(5)===0)p.push(BigInt(m))}return p}
 function map(k,D){let p=[],i=0;while(i<1<<k){let len=1+rnd(8),j=Math.min(1<<k,i+len);if(rnd(3))p.push([i,j,poly(k,D)]);i=j}return p}
 function lookup(P,x){for(let [l,r,p] of P)if(l<=x&&x<r)return val(p,BigInt(x));return null}
 function persist(P,Q,lo,hi,D){let i=0;for(let [l,r,p] of Q){for(let [a,b] of [[l,Math.min(r,lo)],[Math.max(l,hi),r]]){while(a<b){while(i<P.length&&P[i][1]<=a)i++;if(i===P.length||P[i][0]>a)return false;let z=Math.min(b,P[i][1]);if(!eq(p,P[i][2],BigInt(a),BigInt(z),D)[0])return false;a=z}}}return true}
 let eqCases=0,probes=0,expanded=0,farCases=0,farTrue=0,farFalse=0;
 for(let D=0;D<=2;D++)for(let k=1;k<=8;k++)for(let rep=0;rep<150;rep++){let p=poly(k,D),q=rep%3===0?p.slice():poly(k,D),a=rnd(1<<k),b=a+1+rnd((1<<k)-a);let [got,pn]=eq(p,q,BigInt(a),BigInt(b),D);let expected=true;for(let x=a;x<b;x++)expected&&=val(p,BigInt(x))===val(q,BigInt(x));if(got!==expected)throw Error("eq");eqCases++;probes+=pn;expanded+=b-a}
 for(let D=0;D<=2;D++)for(let rep=0;rep<1500;rep++){let k=5,P=map(k,D),Q=rep%4===0?P:map(k,D),lo=rnd(32),hi=lo+rnd(33-lo);let got=persist(P,Q,lo,hi,D);let exp=true;for(let x=0;x<32;x++)if(x<lo||x>=hi){let v=lookup(Q,x);if(v!==null&&v!==lookup(P,x))exp=false}if(got!==exp)throw Error("persist");farCases++;if(got)farTrue++;else farFalse++}
 let H=1n<<100n;let huge=eq([1n,2n],[1n,2n],0n,H,2);let bad=eq([1n,2n],[1n,2n,1n<<99n],0n,H,2);if(!huge[0]||bad[0])throw Error("huge");
 let gcd=(a,b)=>b?gcd(b,a%b):a;
 class F{constructor(a,b=1n){if(b<0){a=-a;b=-b}let g=gcd(a<0?-a:a,b);this.a=a/g;this.b=b/g}add(y){return new F(this.a*y.b+y.a*this.b,this.b*y.b)}sub(y){return this.add(new F(-y.a,y.b))}mul(y){return new F(this.a*y.a,this.b*y.b)}div(y){return new F(this.a*y.b,this.b*y.a)}lt(y){return this.a*y.b<y.a*this.b}str(){return this.a+"/"+this.b}num(){return Number(this.a)/Number(this.b)}}
 const c=new F(623n,500n),s=new F(623n,1000n),one=new F(1n);let A=[one,c.add(s).sub(one),1];let R=([m,v,l])=>c.mul(c.add(s.mul(new F(BigInt(l))))).mul(v).div(c.add(s));function B(x,y){let t=R(x).mul(y[0]),m=x[0].lt(t)?t:x[0];return [m,one.div(one.div(c.add(s).mul(x[0])).add(one.div(R(x).mul(y[1])))),y[2]+1]}let X=B(A,A),Y=B(B(X,X),B(X,A)),Z=B(Y,Y),T=B(Z,Z),r=R(T),ss=c.mul(T[0]).mul(s);if(!r.lt(one)||!ss.lt(one))throw Error("BW");
 return {eqCases,probes,expanded,farCases,farTrue,farFalse,huge:{width:"2^100",equalProbes:huge[1],unequalProbes:bad[1]},bw:{R:r.num(),space:ss.num(),R_exact:r.str(),space_exact:ss.str(),ell:T[2]}};
}
console.log(JSON.stringify(run(),null,2));
