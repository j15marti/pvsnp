// Run with node. Exhaustive finite semantic checks; not an asymptotic benchmark.
const result=(function check(){
  const assert=(b,m)=>{if(!b)throw Error(m)};
  function make(n,secret){
    const g=new Map(), add=(id,kind,edges,label=null,bit=null,op=null)=>{assert(!g.has(id),"duplicate");g.set(id,{kind,edges,label,bit,op});};
    const edge=(to,side="")=>({to,side});
    const Y=(id,label,bit,op,t,f,ts="",fs="")=>add(id,"Y",[edge(f,fs),edge(t,ts)],label,bit,op);
    const M=(id,to)=>add(id,"M",[edge(to)]);
    const fail=id=>add(id,"F",[]);
    const A=i=>`a${i}`, start=j=>`r0_${j}`, R=(i,j)=>`r${i}_${j}`, V=(i,j)=>`v${i}_${j}`, T=j=>`t${j}`;
    add("p0","P",[edge("entry","0")]);add("p1","P",[edge("entry","1")]);M("entry",A(0));
    for(let i=0;i<n;i++){
      const p=`P${i}`,q=`N${i}`, a=A(i), m=`am${i}`;
      Y(a,p,1,1,`at${i}`,`af${i}`);
      Y(`at${i}`,q,1,0,m,`ft${i}`,"1");fail(`ft${i}`);
      Y(`af${i}`,p,1,0,`af2${i}`,`ff${i}`);fail(`ff${i}`);
      Y(`af2${i}`,q,1,1,m,`ff2${i}`,"0");fail(`ff2${i}`);
      M(m,i+1<n?A(i+1):"pad0");
      Y(`pad${i}`,`L${i}`,0,0,start(i+1),i+1<n?`pad${i+1}`:start(0));
    }
    for(let i=0;i<n;i++)for(let j=0;j<=n;j++){
      let s=secret===null?0:(secret>>i)&1;
      const dest=a=>`m${i+1}_${(j+(a^s))%(n+1)}`;
      Y(R(i,j),`P${i}`,0,1,dest(1),V(i,j),"1");
      Y(V(i,j),`N${i}`,0,1,dest(0),`rf${i}_${j}`,"0");
      fail(`rf${i}_${j}`);
      M(`m${i+1}_${j}`,i+1<n?R(i+1,j):T(j));
    }
    for(let j=0;j<=n;j++){
      Y(T(j),"T",secret!==null&&j===0?1:0,1,j<2?"collect1":`collect${j}`,`tf${j}`,String(j));fail(`tf${j}`);
    }
    for(let j=1;j<=n;j++)M(`collect${j}`,j===n?"exit":`collect${j+1}`);
    add("exit","S",[]);
    const indeg=new Map([...g.keys()].map(k=>[k,0]));
    for(const [id,v] of g)for(const e of v.edges){assert(g.has(e.to),"missing target");indeg.set(e.to,indeg.get(e.to)+1);}
    let doors=0;
    for(const [id,v] of g){
      let d=indeg.get(id);
      if(v.kind==="Y"){doors++;assert(d===1&&v.edges.length===2,"bad Y");}
      if(v.kind==="M")assert(d===2&&v.edges.length===1,"bad merge");
      if(v.kind==="P")assert(d===0&&v.edges.length===1,"bad port");
      if(v.kind==="F"||v.kind==="S")assert(d===1&&v.edges.length===0,"bad terminal");
    }
    assert(doors===2*n*n+8*n+1,"door count");
    let stack=[...indeg].filter(([k,v])=>v===0).map(([k])=>k),count=0;
    while(stack.length){const k=stack.pop();count++;for(const e of g.get(k).edges){let d=indeg.get(e.to)-1;indeg.set(e.to,d);if(d===0)stack.push(e.to);}}
    assert(count===g.size,"not DAG");
    return g;
  }
  function run(g,n,x,wrong=-1){
    let id="p0",side="",J=0,trace=[],state=new Map(),step=0;
    while(true){
      let v=g.get(id), b=v.kind==="Y"?(state.has(v.label)?state.get(v.label):v.bit):null;
      trace.push([v.kind,v.label,b,v.kind==="M"?side:""]);
      if(id.startsWith("t")&&v.kind==="Y")return {trace,J,result:b};
      if(v.kind==="F")return {trace,J,result:0};
      let a=0;
      if(v.kind==="Y"){
        J++;
        if(/^a\d+$/.test(id))a=(x>>Number(id.slice(1)))&1;
        else if(/^at|^af/.test(id))a=1;
        else if(/^r\d+_/.test(id)){
          let i=Number(id.slice(1).split("_")[0]);a=i===wrong?0:(x>>i)&1;
        }else if(/^v\d+_/.test(id)){
          let i=Number(id.slice(1).split("_")[0]);a=i===wrong?0:1;
        }
        assert(!a||b===1,"illegal crossing");
        if(a&&!state.has(v.label))state.set(v.label,v.op);
      }
      const e=v.edges[a];assert(e,"no edge");id=e.to;side=e.side;
      assert(++step<g.size,"cycle");
    }
  }
  let comparisons=0,wrongChecks=0,graphs=0;
  for(let n=1;n<=6;n++){
    const nullG=make(n,null);graphs++;
    let base=[];
    for(let x=0;x<2**n;x++){
      const z=run(nullG,n,x);
      assert(z.result===0,"null accepted");
      let zeros=n-x.toString(2).split("1").length+1;
      assert(z.J===4*n+2*zeros,"clock");
      base.push(z);
    }
    for(let s=0;s<2**n;s++){
      const g=make(n,s);graphs++;
      for(let x=0;x<2**n;x++){
        const z=run(g,n,x);
        assert(z.result===Number(x===s),"singleton");
        const a=z.trace.slice(0,-1),b=base[x].trace.slice(0,-1);
        assert(JSON.stringify(a)===JSON.stringify(b),"prefix leak");
        assert(z.J===base[x].J,"clock difference");
        if(x!==s)assert(JSON.stringify(z.trace)===JSON.stringify(base[x].trace),"nonmatch leak");
        comparisons++;
        for(let i=0;i<n;i++){
          let u=run(g,n,x,i),v=run(nullG,n,x,i);
          assert(JSON.stringify(u)===JSON.stringify(v),"deviation leak");
          wrongChecks++;
        }
      }
    }
  }
  return {graphs,comparisons,wrongChecks,discrepancies:0};
})();
console.log(result);
