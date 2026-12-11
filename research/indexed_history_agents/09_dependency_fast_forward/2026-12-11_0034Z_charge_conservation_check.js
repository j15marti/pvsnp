// Finite explicit sanity checker, not a compact event-index implementation.
// Node.js 18+; no dependencies.
function runTests() {
  const mod=(x,p)=>((x%p)+p)%p;
  let graphs=0, rows=0, localAssignments=0, acceptedLocal=0, mutations=0, reachChoices=0, reachSets=0;
  function build(p,m,h){
    let next=m;
    const blocks=[];
    function add(kind,vars,terms,c,op=0){blocks.push({kind,vars,terms,c,op});}
    for(let side=0;side<2;side++){
      let word=Array.from({length:m},(_,i)=>i);
      const sign=side===0?1:-1;
      for(let t=0;t<h+side;t++){
        const j=(side===0?t:2*t+1)%(m-1);
        const a=word[j], b=word[j+1], r=next++, x=next++,y=next++;
        add("step",[a,b,r,x,y],[[a,sign],[b,sign],[x,-sign],[y,-sign]],0,(t+side)%3);
        word[j]=x;word[j+1]=y;
      }
      let a=word[0];
      for(let j=1;j<m;j++){
        const b=word[j],x=next++;
        add("fold",[a,b,x],[[a,sign],[b,sign],[x,-sign]],0);
        a=x;
      }
      add("terminal",[a],[[a,sign]],mod(sign*side,p),side);
    }
    const terms=blocks.flatMap((b,i)=>b.terms.map(([v,s],j)=>({v,s,i,j})));
    const by=new Map();
    for(let k=0;k<terms.length;k++){
      const t=terms[k], old=by.get(t.v);
      if(old===undefined){by.set(t.v,k);}else{
        if(terms[old].mate!==undefined)throw Error("third occurrence");
        t.mate=old;terms[old].mate=k;
      }
    }
    if(terms.some(t=>t.mate===undefined))throw Error("unmatched");
    const prefix=[0];for(const b of blocks)prefix.push(mod(prefix.at(-1)+b.c,p));
    return {p,blocks,terms,prefix};
  }
  function validLocal(b,vals,p) {
    if(b.kind==="step"){
      const [a,c,r,x,y]=vals;
      if(b.op===0)return x===mod(a+r,p)&&y===mod(c-r,p);
      if(b.op===1)return x===c&&y===a;
      return x===mod(a+c,p)&&y===0;
    }
    if(b.kind==="fold")return vals[2]===mod(vals[0]+vals[1],p);
    if(b.kind==="terminal")return vals[0]===b.op;
    return false;
  }
  function check(g,count=false){
    const {p,blocks,terms,prefix}=g;
    if(prefix.length!==blocks.length+1||prefix[0]!==0||prefix.at(-1)===0)return false;
    let pos=0;
    for(let i=0;i<blocks.length;i++){
      const b=blocks[i];
      if(prefix[i+1]!==mod(prefix[i]+b.c,p))return false;
      for(let j=0;j<b.terms.length;j++){
        const t=terms[pos++];
        if(!t||t.i!==i||t.j!==j||t.v!==b.terms[j][0]||t.s!==b.terms[j][1]||!b.vars.includes(t.v))return false;
      }
      const total=p**b.vars.length;
      for(let n=0;n<total;n++){
        let a=n;const vals=b.vars.map(()=>{const v=a%p;a=Math.floor(a/p);return v;});
        if(count)localAssignments++;
        if(!validLocal(b,vals,p))continue;
        if(count)acceptedLocal++;
        let lhs=0;
        for(const [v,s] of b.terms)lhs+=s*vals[b.vars.indexOf(v)];
        if(mod(lhs,p)!==b.c)return false;
      }
    }
    if(pos!==terms.length)return false;
    for(let k=0;k<terms.length;k++){
      const t=terms[k],u=terms[t.mate];
      if(!u||t.mate===k||u.mate!==k||u.v!==t.v||mod(u.s+t.s,p)!==0)return false;
    }
    return true;
  }
  for(const p of [2,3,4])for(let m=2;m<=6;m++)for(const h of [1,3,7,12]){
    const g=build(p,m,h);
    if(!check(g,true))throw Error("honest certificate rejected");
    graphs++;rows+=g.blocks.length;
    const clone=()=>JSON.parse(JSON.stringify(g));
    let z=clone();z.terms[0].mate=0;if(check(z))throw Error("self mate");mutations++;
    z=clone();z.terms[0].v=z.terms[0].v+999;if(check(z))throw Error("wrong variable");mutations++;
    z=clone();z.prefix[1]=mod(z.prefix[1]+1,p);if(check(z))throw Error("wrong prefix");mutations++;
    z=clone();z.blocks.at(-1).op=0;if(check(z))throw Error("satisfiable terminals");mutations++;
  }
  for(const p of [2,3,4])for(let m=2;m<=7;m++)for(let b=0;b<p;b++){
    const found=new Set(), target=p**(m-1);
    for(let v=0;v<target;v++){
      let a=v;const x=Array(m).fill(0);x[0]=b;
      for(let j=0;j<m-1;j++){const r=a%p;a=Math.floor(a/p);x[j]=mod(x[j]+r,p);x[j+1]=mod(x[j+1]-r,p);}
      if(mod(x.reduce((s,v)=>s+v,0),p)!==b)throw Error("charge changed");
      found.add(x.join(","));reachChoices++;
    }
    if(found.size!==target)throw Error("not all fiber");
    reachSets++;
  }
  return {graphs,rows,localAssignments,acceptedLocal,mutations,reachChoices,reachSets,discrepancies:0};
}
console.log(JSON.stringify(runTests(),null,2));
