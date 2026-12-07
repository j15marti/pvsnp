function check(){
let seed=123456789; function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
const truth=(l,x)=>l>0?((x>>(l-1))&1)!==0:((x>>(-l-1))&1)===0;
const clause=(c,x)=>c.some(l=>truth(l,x));
function assert(b,m){if(!b)throw Error(m)}
function reach(g,enabled){let a=Array(g.length+2).fill(false);a[g.length]=true;for(let i=g.length-1;i>=0;i--){let [l,on,off]=g[i];a[i]=a[off]||(enabled(l)&&a[on])}return a[0]}
function local(g,x){let seen=new Set(),ok=false,H=0;function visit(i){H++;if(i===g.length){ok=true;return}if(i===g.length+1)return;const [l,on,off]=g[i];visit(off);if(truth(l,x))visit(on);else seen.add(l)}visit(0);return {ok,C:[...seen],H}}
function allCuts(g,n,k){let out=[];function rec(i,ls){if(!reach(g,l=>!ls.includes(l)))out.push(ls.slice());if(ls.length===k)return;for(let j=i;j<=n;j++)for(const l of [j,-j])rec(j+1,[...ls,l])}rec(1,[]);return out}
function backdoor(cs,b,B=[]){let bad=cs.map(c=>c.map(Math.abs).filter(v=>!B.includes(v))).find(c=>c.length>=3);if(!bad)return B;if(!b)return null;for(const v of bad.slice(0,3)){let r=backdoor(cs,b-1,[...B,v]);if(r)return r}return null}
function bruteB(cs,n,b){for(let m=0;m<(1<<n);m++){let B=Array.from({length:n},(_,i)=>i+1).filter(i=>m&(1<<(i-1)));if(B.length<=b&&cs.every(c=>c.filter(l=>!B.includes(Math.abs(l))).length<=2))return B}return null}
let stats={graphs:0,assignments:0,cutSoundness:0,widthEquivalence:0,backdoorChecks:0,hostileChecks:0};
for(let z=0;z<500;z++){
 let n=1+rnd(5),s=1+rnd(8),g=Array.from({length:s},(_,i)=>[(1+rnd(n))*(rnd(2)?1:-1),i+1+rnd(s+1-i),i+1+rnd(s+1-i)]);
 stats.graphs++;
 const C2=allCuts(g,n,2),C3=allCuts(g,n,3);
 for(let x=0;x<(1<<n);x++){
  let r=reach(g,l=>truth(l,x)),q=local(g,x);assert(q.ok===r,"local vs recurrence");stats.assignments++;
  if(!r){assert(!clause(q.C,x),"cut violated");assert(!reach(g,l=>!q.C.includes(l)),"structural cut");for(let y=0;y<(1<<n);y++){assert(!reach(g,l=>truth(l,y))||clause(q.C,y),"cut soundness");stats.cutSoundness++}}
  for(const [k,C] of [[2,C2],[3,C3]]){let f=C.every(c=>clause(c,x));assert(!r||f,"necessary");let possible=C.some(c=>c.length<=k&&!clause(c,x));assert(f===!possible,"coverage");stats.widthEquivalence++}
 }
 for(let b=0;b<=n;b++){assert(!!backdoor(C3,b)===!!bruteB(C3,n,b),"backdoor");stats.backdoorChecks++}
}
for(let n=1;n<=8;n++){
 let g=[];for(let i=0;i<n;i++){g.push([i+1,2*i+1,i===n-1?2*n+1:2*i+2]);g.push([-(i+1),2*n,2*n+1])}
 for(let x=0;x<(1<<n);x++){let q=local(g,x);assert(!q.ok&&q.C.length===n,"contradictory branches");for(let y=0;y<(1<<n);y++){assert(clause(q.C,y)===(x!==y),"one assignment excluded");stats.hostileChecks++}}
 for(let k=0;k<n;k++){assert(allCuts(g,n,k).length===0,"no small cut");stats.hostileChecks++}
}
return stats;
}
console.log(JSON.stringify(check(),null,2));
