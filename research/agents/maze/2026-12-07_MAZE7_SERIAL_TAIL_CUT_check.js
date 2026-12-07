// Finite checker of MAZE7-STC, run with node. Analytical proof covers arbitrary reset-delimited actions.
function check(){
 let assertions=0;function ok(x,msg){if(!x)throw Error(msg);assertions++}
 let rows=[];
 for(let b=1;b<=7;b++){
  const z=b,w=b+1,r=b+2,s=b+3,V=b+4;
  const lit=(j,sgn=true)=>sgn?j+1:-(j+1);
  let C=[];
  for(let g of [z,w])for(let e of [false,true])for(let f of [false,true])C.push([lit(g,false),lit(r,e),lit(s,f)]);
  C.push([lit(0),lit(w),lit(z)]);
  for(let j=1;j<b;j++)C.push([lit(j),lit(j-1,false),lit(z)]);
  C.push([lit(b-1,false),lit(w),lit(z)]);
  C.push([lit(w,false),lit(0),lit(z,false)]);
  const q=C.length,D=4*V+3*q+1;
  ok(q===b+10&&D===7*b+47,"size");
  const variants=Array.from({length:b+1},(_,i)=>C.map((c,j)=>c.map((l,k)=>k===2&&(j===8+i||j===q-1)?-l:l)));
  const signature=f=>f.flat().sort((a,b)=>a-b).join(",");
  let ns=0,vs=Array(b+1).fill(0),min=Array(b+1).fill(Infinity),traceChecks=0;
  for(let f of variants){ok(signature(f)===signature(C),"signed counts");ok(f.every((c,i)=>c.every((l,j)=>Math.abs(l)===Math.abs(C[i][j]))),"unsigned incidence")}
  for(let x=0;x<2**V;x++){
   const val=l=>Boolean((x>>(Math.abs(l)-1))&1)===(l>0);
   const zeros=V-x.toString(2).replace(/0/g,"").length;
   let prefix=true,cost=1+2*V+zeros;
   for(let j=0;j<q;j++){
    if(!prefix)break;
    let c=C[j],first=c.findIndex(val);
    if(j>=8&&j<q-1){
     ok(!val(c[2]),"reachable tail must be closed");
     min[j-8]=Math.min(min[j-8],cost+2);
    }
    for(let i=0;i<b+1;i++)for(let k=0;k<3;k++){
     const different=variants[i][j][k]!==c[k]||val(variants[i][j][k])!==val(c[k]);
     ok(different===(j===i+8&&k===2),"local difference on reachable clause");traceChecks++;
    }
    if(first<0)prefix=false;else cost+=first+1;
   }
   if(C.every(c=>c.some(val)))ns++;
   for(let i=0;i<b+1;i++)if(variants[i].every(c=>c.some(val)))vs[i]++;
  }
  ok(ns===0&&vs.every(x=>x===4),"SAT counts");
  ok(min.every((x,i)=>x===2*V+13+i),"exact minima");
  const clock=min.reduce((a,b)=>a+b,0);
  ok(clock===(b+1)*(2*V+12)+(b+1)*(b+2)/2,"clock sum");
  rows.push({b,V,q,D,clock,traceChecks});
 }
 return {assertions,rows}
}
console.log(JSON.stringify(check(),null,2));
