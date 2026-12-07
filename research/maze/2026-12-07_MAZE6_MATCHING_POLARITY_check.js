function checker(){
 let seed=3761, formulas=0, fixed=0, topology=0, disjoint=0, sat=0;
 const rng=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;};
 const ok=(x,m)=>{if(!x)throw Error(m);};
 function graph(F,n){
  const G=[[],[]], exit=0, fail=()=>{G.push([]);return G.length-1;};
  const add=e=>(G.push(e),G.length-1);
  const ord=t=>add([[t,0]]);
  const gate=(l,y,b)=>add([[y,l],[b,0]]);
  let k=0;const C=F.map(c=>c.map(l=>({l,o:++k})));
  let t=exit;
  for(const c of C.slice().reverse()){
   if(c.length===1){t=gate(-c[0].o,t,fail());continue;}
   let m=ord(t), next=gate(-c[c.length-1].o,m,fail());
   for(let j=c.length-2;j>=0;j--){
    if(j>0){const a=ord(m);next=gate(-c[j].o,a,next);m=a;}
    else next=gate(-c[j].o,m,next);
   }
   t=next;
  }
  const cut=t;
  for(let i=n;i>=1;i--){
   let a=C.flat().filter(x=>x.l===i).map(x=>x.o), b=C.flat().filter(x=>x.l===-i).map(x=>x.o);
   if(!a.length||!b.length)return null;
   const m=ord(t);
   const chain=(ls,end)=>ls.slice().reverse().reduce((v,l)=>gate(l,v,fail()),end);
   const b1=chain(b,m), a1=chain(a.slice(1),m);
   t=gate(a[0],a1,b1);
  }
  return {G,entry:t,k,C,cut};
 }
 function check(F,n){
  const h=graph(F,n);if(!h)return;
  const {G,entry,k,C,cut}=h;const indeg=G.map(()=>0),count=new Map();
  for(let v=0;v<G.length;v++){let e=G[v];ok(e.length<=2,"degree");if(e.length===2)ok(e.filter(z=>z[1]===0).length===1,"bypass");for(let [w,l] of e){ok(w<v,"DAG");indeg[w]++;if(l)count.set(l,(count.get(l)||0)+1);if(v<=cut)ok(l<=0,"suffix");else ok(l>=0,"prefix");}}
  for(let v=0;v<G.length;v++){ok(indeg[v]+G[v].length<=3,"subcubic");if(G[v].length===2)ok(indeg[v]<=1,"split");if(indeg[v]===2)ok(G[v].length===1&&G[v][0][1]===0,"merge");}
  for(let i=1;i<=k;i++)ok(count.get(i)===1&&count.get(-i)===1,"matching");
  topology++;let found=false, truth=false;
  for(let x=0;x<2**n;x++)truth||=F.every(c=>c.some(l=>Boolean(x&(1<<(Math.abs(l)-1)))===(l>0)));
  for(let y=0;y<2**k;y++){
   const bit=o=>Boolean(y&(1<<(o-1)));
   const R=G.map(()=>false);R[0]=true;
   for(let v=1;v<G.length;v++)R[v]=G[v].some(([w,l])=>R[w]&&(l===0||bit(Math.abs(l))===(l>0)));
   const analytic=Array.from({length:n},(_,i)=>i+1).every(i=>[i,-i].some(l=>C.flat().filter(z=>z.l===l).every(z=>bit(z.o))))&&C.every(c=>c.some(z=>!bit(z.o)));
   ok(R[entry]===analytic,"fixed recurrence");found||=R[entry];fixed++;
  }
  ok(found===truth,"SAT equivalence");formulas++;sat+=Number(truth);
 }
 const cls=[[1,2],[1,-2],[-1,2],[-1,-2]];
 for(let mask=1;mask<16;mask++)check(cls.filter((_,i)=>mask&(1<<i)),2);
 for(let t=0;t<100;t++){let F=[];for(let j=0;j<2+rng(3);j++){let c=[];for(let i=1;i<=3;i++)c.push((rng(17)%2?1:-1)*i);F.push(c);}check(F,3);}
 for(let k=1;k<=8;k++){
  const rows=new Set();for(let a=0;a<2**k;a++){let row="";for(let b=0;b<2**k;b++){const feasible=(a&b)===0;let found=false;for(let x=0;x<2**k;x++){if((x&a)===a&&(x&b)===0){found=true;break;}}ok(feasible===found,"compatibility");row+=Number(feasible);disjoint++;}rows.add(row);}ok(rows.size===2**k,"distinct rows");
 }
 return {formulas,sat,fixed,topology,disjoint,assertion_failures:0};
}
console.log(checker());
