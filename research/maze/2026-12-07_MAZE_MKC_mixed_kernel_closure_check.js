function checker(){
const assert=(c,m)=>{if(!c)throw Error(m)};
const pc=x=>{let c=0;for(;x;x&=x-1)c++;return c};
const par=x=>pc(x)&1, bit=i=>1<<i, mask=n=>bit(n)-1;
const B=C=>({t:"B",C}), A=C=>({t:"A",C});
function lin(n,C){
 let rows=C.map(([m,b])=>[m,b]), piv=[],r=0;
 for(let i=0;i<n;i++){let j=rows.findIndex(([m],k)=>k>=r&&(m&bit(i)));if(j<0)continue;
 [rows[r],rows[j]]=[rows[j],rows[r]];for(let k=0;k<rows.length;k++)if(k!==r&&(rows[k][0]&bit(i))){rows[k][0]^=rows[r][0];rows[k][1]^=rows[r][1]}
 piv.push(i);r++}
 if(rows.some(([m,b])=>!m&&b))return null;
 let x=0;for(let k=0;k<r;k++)if(rows[k][1])x|=bit(piv[k]);
 let basis=[];for(let i=0;i<n;i++)if(!piv.includes(i)){let v=bit(i);for(let k=0;k<r;k++)if(rows[k][0]&bit(i))v|=bit(piv[k]);basis.push(v)}
 return {x,basis};
}
function clauses(n){let a=[[0,0]];for(let i=0;i<n;i++){a.push([bit(i),0],[0,bit(i)]);for(let j=i+1;j<n;j++)for(let s=0;s<4;s++){let p=(s&1?bit(i):0)|(s&2?bit(j):0);a.push([p,(bit(i)|bit(j))^p])}}return a}
function evalK(K,x){return K.C.every(([p,q])=>K.t==="A"?par(p&x)===q:Boolean((p&x)|(q&~x)))}
function sat2(n,C){
 let g=Array.from({length:2*n},()=>[]),h=g.map(()=>[]);
 const edge=(u,v)=>{g[u].push(v);h[v].push(u)};
 for(const [p,q] of C){let l=[];for(let i=0;i<n;i++){if(p&bit(i))l.push(2*i);if(q&bit(i))l.push(2*i+1)}if(!l.length)return null;if(l.length===1)l.push(l[0]);assert(l.length===2,"not 2CNF");edge(l[0]^1,l[1]);edge(l[1]^1,l[0])}
 let vis=new Set(),order=[];function dfs(u){if(vis.has(u))return;vis.add(u);g[u].forEach(dfs);order.push(u)}for(let i=0;i<2*n;i++)dfs(i);
 let comp=Array(2*n).fill(-1),k=0;function rev(u){if(comp[u]>=0)return;comp[u]=k;h[u].forEach(rev)}for(let i=order.length-1;i>=0;i--)if(comp[order[i]]<0){rev(order[i]);k++}
 let x=0;for(let i=0;i<n;i++){if(comp[2*i]===comp[2*i+1])return null;if(comp[2*i]>comp[2*i+1])x|=bit(i)}
 assert(evalK(B(C),x),"SCC model");return x;
}
function* seeds(n,t,i=0,s=0){yield s;if(t)for(let j=i;j<n;j++)yield* seeds(n,t-1,j+1,s|bit(j))}
function closureModels(n,C,t){
 let a=sat2(n,C);if(a===null)return [];
 let D=C.map(([p,q])=>[(p&~a)|(q&a),(q&~a)|(p&a)]);
 let out=new Set();for(let z of seeds(n,t)){let changed=true,bad=false;
 while(changed&&!bad){changed=false;for(const [p,q] of D)if((z&q)===q){if(!p){bad=true;break}if(!(z&p)){z|=p;changed=true}}}
 if(!bad){assert(evalK(B(C),a^z),"Horn closure model");out.add(a^z)}}
 return [...out];
}
function find(n,K,U=[],E=[]){
 if(K.t==="A"){let rows=K.C.concat(E);for(const [p,q] of U){if(!(p|q))return null;assert(pc(p|q)===1,"unit");rows.push([p|q,p?1:0])}let r=lin(n,rows);return r?r.x:null}
 let C=K.C.concat(U);if(!E.length)return sat2(n,C);assert(E.length<=2,"fixed codim");
 return closureModels(n,C,E.length).find(x=>E.every(([m,b])=>par(x&m)===b))??null;
}
function violate(K,c){
 let [p,q]=c;if(K.t==="A")return {U:[],E:[[p,q^1]]};
 let U=[];for(let m=p;m;m&=m-1)U.push([0,m&-m]);for(let m=q;m;m&=m-1)U.push([m&-m,0]);return {U,E:[]};
}
function points(n,K){
 if(K.t==="B")return closureModels(n,K.C,1);
 let r=lin(n,K.C);return r?[r.x,...r.basis.map(v=>r.x^v)]:[];
}
function hullA(n,L){let P=L.flatMap(K=>points(n,K));if(!P.length)return A([[0,1]]);let a=P[0],orth=lin(n,P.map(x=>[x^a,0])).basis;return A(orth.map(m=>[m,par(m&a)]))}
function hullB(n,L){return B(clauses(n).filter(c=>{let v=violate(B([]),c);return L.every(K=>find(n,K,v.U,v.E)===null)}))}
function testUnion(n,K,L){
 for(const a of L[0].C)for(const b of L[1].C){let u=violate(L[0],a),v=violate(L[1],b);let x=find(n,K,u.U.concat(v.U),u.E.concat(v.E));if(x!==null)return {ok:false,x}}
 return {ok:true}
}
function union(n,L){for(const K of [hullB(n,L),hullA(n,L)])if(testUnion(n,K,L).ok)return K;return null}
function truth(n,K){return Array.from({length:bit(n)},(_,x)=>evalK(K,x)?x:-1).filter(x=>x>=0)}
function canon(n,P){let b=B(clauses(n).filter(c=>P.every(x=>evalK(B([c]),x))));let a=P.length?A(lin(n,P.map(x=>[x^P[0],0])).basis.map(m=>[m,par(m&P[0])])):A([[0,1]]);return [b,a].filter(K=>truth(n,K).length===P.length)}
function eqset(a,b){return a.length===b.length&&a.every((x,i)=>x===b[i])}
let mixed=0,pairs=0,unionTests=0,affineSpans=0,nodeChecks=0,dagChecks=0,nonportfolio=0;
const n=3,all=[];for(let z=0;z<bit(bit(n));z++){let P=Array.from({length:bit(n)},(_,i)=>i).filter(i=>z&bit(i));let L=canon(n,P);for(const K of L)all.push(K)}
const E=[];for(let m=0;m<bit(n);m++)for(let b=0;b<2;b++)E.push([m,b]);
for(const K of all.filter(K=>K.t==="B")){
 let P=truth(n,K);assert(eqset(truth(n,hullA(n,[K])),truth(n,canon(n,truth(n,hullA(n,[K]))).find(k=>k.t==="A"))),"span");
 let expected=Array.from({length:bit(n)},(_,i)=>i).filter(x=>{if(!P.length)return false;let rows=P.map(y=>[y^P[0],0]);return lin(n,rows).basis.every(m=>!par(m&(x^P[0])))});
 assert(eqset(truth(n,hullA(n,[K])),expected),"affine span");affineSpans++;
 for(const e of E)for(const f of E){let rows=[e,f],w=find(n,K,[],rows),p=P.find(x=>rows.every(([m,b])=>par(m&x)===b));assert((w===null)===(p===undefined),"mixed feasibility");if(w!==null)assert(evalK(K,w)&&rows.every(([m,b])=>par(m&w)===b),"mixed witness");mixed++}
}
let seed=123456789;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
for(let i=0;i<3000;i++){
 let L=[all[rnd(all.length)],all[rnd(all.length)]],P=Array.from({length:bit(n)},(_,x)=>x).filter(x=>L.some(K=>evalK(K,x))),types=canon(n,P);let out=union(n,L);
 assert(Boolean(out)===Boolean(types.length),"union portfolio");if(out)assert(eqset(truth(n,out),P),"union exact");else nonportfolio++;
 for(const K of [hullB(n,L),hullA(n,L)]){let t=testUnion(n,K,L);assert(t.ok===eqset(truth(n,K),P),"hull test");if(!t.ok)assert(evalK(K,t.x)&&L.every(A=>!evalK(A,t.x)),"counterexample");unionTests++}pairs++;
}
function guard(K,l){return K.t==="B"?B(K.C.concat([l>0?[bit(l-1),0]:[0,bit(-l-1)]])):A(K.C.concat([[bit(Math.abs(l)-1),l>0?1:0]]))}
function dag(n,nodes){
 let R=[B([[0,0]]),B([])],P=[[],Array.from({length:bit(n)},(_,x)=>x)];let promise=true;
 for(const [a,b,l] of nodes){let p=Array.from({length:bit(n)},(_,x)=>x).filter(x=>P[a].includes(x)||(P[b].includes(x)&&Boolean(x&bit(Math.abs(l)-1))===(l>0)));P.push(p);
 let exact=R[a]&&R[b]?union(n,[R[a],guard(R[b],l)]):null;R.push(exact);let is=Boolean(canon(n,p).length);if(!is)promise=false;if(exact)assert(is&&eqset(truth(n,exact),p),"DAG exact");
 nodeChecks++;
 }
 assert(R.every(Boolean)===promise,"all local promise");dagChecks++;return {R,P};
}
for(let i=0;i<500;i++){let V=[];for(let j=0;j<9;j++)V.push([rnd(j+2),rnd(j+2),(rnd(2)?1:-1)*(1+rnd(3))]);dag(3,V)}
// Parity state gadget: bypass enters mandatory negative guard, not negation on bypass.
let V=[],add=(a,b,l)=>{V.push([a,b,l]);return V.length+1};let state=[1,0];for(let i=3;i>=1;i--){let next=[];for(let s=0;s<2;s++){let neg=add(0,state[s],-i);next[s]=add(neg,state[s^1],i)}state=next}let d=dag(3,V);assert(d.R.every(Boolean)&&d.P[state[0]].length===4&&canon(3,d.P[state[0]]).every(k=>k.t==="A"),"parity gadget");
// A non-bijunctive non-affine three-literal clause.
assert(canon(3,[1,2,3,4,5,6,7]).length===0,"3-clause");
// Native exact-one selector controls for all literal-value triples.
let selectorChecks=0;for(let x=0;x<8;x++){let good=[];for(let s=0;s<8;s++)if(par(s)===1&&pc(s)<=1&&(s&x)===s)good.push(s);assert(good.length===pc(x),"selector encoding");selectorChecks+=8}
return {mixed,pairs,unionTests,affineSpans,nodeChecks,dagChecks,nonportfolio,selectorChecks,assertionFailures:0}
}
console.log(JSON.stringify(checker(),null,2));
