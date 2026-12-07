function check(){
 let checks=0,seed=20261207;
 const rng=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;};
 const assert=(b,msg)=>{checks++;if(!b)throw Error(msg);};
 const pc=x=>{let r=0;while(x){r+=x&1;x>>>=1;}return r;};
 const clause=(vs,r)=>vs.map((v,i)=>(r>>i&1)?-v:v);
 const groups=(clauses,k)=>{const M=new Map();for(const c of clauses){const a=c.slice().sort((x,y)=>Math.abs(x)-Math.abs(y)),vs=a.map(Math.abs),s=vs.join(","),r=a.reduce((m,l,i)=>m+((l<0?1:0)<<i),0);assert(vs.length===k&&new Set(vs).size===k,"proper scope");if(!M.has(s))M.set(s,{vs,bad:new Set()});M.get(s).bad.add(r);}return [...M.values()];};
 const norm=F=>F.map(c=>c.slice().sort((a,b)=>Math.abs(a)-Math.abs(b)).join(",")).sort().join(";");
 const bit=v=>1n<<BigInt(v-1);
 function project(n,eq,I,fixed){
   const rhs=1n<<BigInt(n), all=rhs-1n, im=I.reduce((r,v)=>r|bit(v),0n), ext=all^im;
   let rows=eq.slice(),p=0;
   const order=[...Array.from({length:n},(_,i)=>i+1).filter(v=>!(im&bit(v))),...I];
   for(const v of order){let j=p;while(j<rows.length&&!(rows[j]&bit(v)))j++;if(j===rows.length)continue;[rows[j],rows[p]]=[rows[p],rows[j]];for(let k=0;k<rows.length;k++)if(k!==p&&(rows[k]&bit(v)))rows[k]^=rows[p];p++;}
   const fm=[...fixed.keys()].reduce((r,v)=>r|bit(v),0n), val=[...fixed].reduce((r,[v,b])=>b?r|bit(v):r,0n);
   let count=0;
   for(const r of rows){if(r&ext)continue;const a=r&all;if(!a){if(r&rhs)return false;continue;}if(a&~fm)return false;let x=a&val,b=0;while(x){b^=1;x&=x-1n;}if(b!==Number(!!(r&rhs)))return false;count++;}
   return count===fixed.size;
 }
 function generate(F,kind){
   const v=Math.max(...F.flat().map(Math.abs));let n=v,A=[],out=[];
   const gate=(a,b,op)=>{const c=++n;for(let r=0;r<4;r++){const x=r&1,y=(r>>1)&1,ans=op(x,y);A.push(clause([Math.abs(a),Math.abs(b),c],(x^(a<0?1:0))+2*(y^(b<0?1:0))+4*(1^ans)));}return c;};
   if(kind==="TEM"){
     for(const c of F){const u=gate(-c[0],-c[1],(x,y)=>x&y),f=gate(u,-c[2],(x,y)=>x&y),y=++n,z=gate(y,f,(x,y)=>x^y);out.push(y,z);}
     const p=++n,q=++n;for(const z of out)for(let r=0;r<4;r++)A.push(clause([z,p,q],1+2*r));
   }else{
     const p=++n,q=++n,r=++n;
     for(const c of F){const y=++n,z=++n;for(let a=0;a<32;a++){const f=c.every((l,i)=>((a>>i)&1)===(l<0?1:0))?1:0;if(f^((a>>3)&1)^((a>>4)&1))A.push(clause([...c.map(Math.abs),y,z],a));if(((a>>3)&1)^((a>>4)&1))A.push(clause([p,q,r,y,z],a));}}
   }
   return {n,A};
 }
 function tem(A,n){
   const g=groups(A,3),eq=[],G=new Map(),rhs=1n<<BigInt(n);
   for(const {vs,bad} of g){assert(bad.size===4,"four bad rows");const good=Array.from({length:8},(_,i)=>i).filter(i=>!bad.has(i));let a=0,b=0;for(let m=1;m<8;m++){const t=pc(m&good[0])%2;if(good.every(r=>pc(m&r)%2===t)){a=m;b=t;break;}}if(a){eq.push(vs.reduce((s,v,i)=>s|((a>>i&1)?bit(v):0n),b?rhs:0n));continue;}
     const counts=vs.map((_,i)=>good.filter(r=>r>>i&1).length),idx=counts.findIndex(c=>c===1||c===3);assert(idx>=0&&counts.filter(c=>c!==2).length===1,"unique rare output");const rare=counts[idx]===1?1:0,r=good.find(r=>(r>>idx&1)===rare),ins=vs.map((v,i)=>[v,r>>i&1]).filter((_,i)=>i!==idx);assert(!G.has(vs[idx]),"fresh output");G.set(vs[idx],{rare,ins});
   }
   const used=new Map([...G.keys()].map(v=>[v,0]));for(const {ins} of G.values())for(const [v] of ins)if(used.has(v))used.set(v,used.get(v)+1);
   const fixed=new Map(),I=new Set(),F=[],seen=new Set();
   for(const [v,g] of G){I.add(v);g.ins.forEach(([u])=>I.add(u));if(used.get(v))continue;const parents=g.ins.filter(([u])=>G.has(u));assert(parents.length===1,"terminal chain");const [u,b]=parents[0],h=G.get(u);assert(b===h.rare&&used.get(u)===1&&h.ins.every(([w])=>!G.has(w)),"private intermediate");const ins=[...h.ins,...g.ins.filter(([w])=>w!==u)];assert(new Set(ins.map(([w])=>w)).size===3,"distinct source inputs");F.push(ins.map(([w,b])=>b?-w:w));fixed.set(v,1^g.rare);seen.add(v);seen.add(u);}
   assert(seen.size===G.size,"all AND gates covered");
   assert(project(n,eq,[...I],fixed),"TEM affine projection");return F;
 }
 function lcm(A,n){
   const g=groups(A,5),parts=[],F=[],source=new Set();let next=n;
   for(const {vs,bad} of g){assert(bad.size===16,"sixteen bad rows");let a=Array.from({length:32},(_,r)=>Number(bad.has(r)));for(let i=0;i<5;i++)for(let r=0;r<32;r++)if(r>>i&1)a[r]^=a[r^(1<<i)];const cub=a.map((b,r)=>b&&pc(r)===3?r:0).filter(Boolean);let fvar=0;
     if(cub.length){assert(cub.length===1,"one cubic");const m=cub[0],is=Array.from({length:5},(_,i)=>i).filter(i=>m>>i&1),sg=is.map(i=>a[m^(1<<i)]),c=is.map((i,j)=>sg[j]?vs[i]:-vs[i]);F.push(c);c.forEach(l=>source.add(Math.abs(l)));let f=Array.from({length:32},(_,r)=>is.every((i,j)=>(r>>i&1)===(1^sg[j]))?1:0);for(let i=0;i<5;i++)for(let r=0;r<32;r++)if(r>>i&1)f[r]^=f[r^(1<<i)];a=a.map((b,r)=>b^f[r]);fvar=++next;
     }assert(a.every((b,r)=>!b||pc(r)<=1),"affine remainder");parts.push({vs,a,fvar});
   }
   const fixed=new Map(),eq=[],rhs=1n<<BigInt(next);
   for(const {vs,a,fvar} of parts){let row=a[0]?rhs:0n;for(let i=0;i<5;i++)if(a[1<<i]){assert(!source.has(vs[i]),"mask independent of source");row|=bit(vs[i]);}if(fvar){fixed.set(fvar,0);row|=bit(fvar);}eq.push(row);}
   assert(project(next,eq,[...fixed.keys()],fixed),"LCM affine projection");return F;
 }
 let cases=0;
 for(const kind of ["TEM","LCM"])for(let t=0;t<200;t++){
   const q=t<8?1:1+rng(8),F=[];
   for(let j=0;j<q;j++){const vs=j%2?[2,3,4]:[1,2,3];F.push(clause(vs,t<8?t:rng(8)));}
   const {n,A}=generate(F,kind),p=Array.from({length:n},(_,i)=>i+1);
   for(let i=n-1;i>0;i--){const j=rng(i+1);[p[i],p[j]]=[p[j],p[i]];}
   const flip=p.map(()=>rng(2)),rename=c=>c.map(l=>Math.sign(l)*(flip[Math.abs(l)-1]?-1:1)*p[Math.abs(l)-1]);
   const B=A.map(rename);for(let i=B.length-1;i>0;i--){const j=rng(i+1);[B[i],B[j]]=[B[j],B[i]];}
   const Q=kind==="TEM"?tem(B,n):lcm(B,n);
   assert(norm(Q)===norm(F.map(rename)),"exact original clauses after signed permutation");cases++;
 }
 return {checks,cases,seed:20261207};
}
console.log(check());
