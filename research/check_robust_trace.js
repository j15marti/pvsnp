// Run with node research/check_robust_trace.js
"use strict";
(() => {
  const check=v=>{ if(!v) throw Error("invariant failed"); };
  const mux=(s,a,b)=>s?b:a;
  function gate(field,s,u,v,z,route=0){
    const b=(field>>(1-s))&15;
    return route^(b===0?(1^(u&v)):
      ((b&1)&u&v)^(((b>>1)&1)&u&z)^(((b>>2)&1)&v&z)^(((b>>3)&1)&u&v&z));
  }
  let local=0,robust=0,queries=0,parity=0,paths=0;
  for(let i=0;i<64;i++){
    const [x,y,z,w,p,q]=Array.from({length:6},(_,j)=>(i>>j)&1);
    check(gate(2,0,x,x,0)===x);
    check(gate(15,x,z,mux(x,w,y),mux(z,x,w))===((x&y)^(z&w)));
    check(gate(15,0,0,0,0,x)===x);
    const valid=(L,T)=>[0,1].filter(v=>v===gate(16,0,mux(p,0,v),mux(q,0,L),T,1));
    const checks=[valid(1^z,1^x),valid(1^z,1^y),valid(z,x&y)];
    check(checks.every(a=>a.length===1&&a[0]===1)===Boolean(!(p&q)||(z^(x&y))));
    check([0,1].filter(v=>v===gate(0,0,v,1^p,0)).length===p);
    local++;
  }
  function clique(n,k,edge){
    for(let x=0;x<(1<<n);x++) {
      let ok=true,count=0;
      for(let i=0;i<n;i++)if(x>>i&1){
        count++;
        for(let j=0;j<i;j++)if((x>>j&1)&&!edge(j,i))ok=false;
      }
      if(ok&&count===k)return true;
    }
    return false;
  }
  for(let H=0;H<64;H++){
    const pair=(i,j)=>H>>(j*(j-1)/2+i)&1;
    const yes=clique(4,3,pair);
    for(let removed=-1;removed<8;removed++) {
      const edge=(i,j)=>j<4?pair(i,j):i<4&&2*i+j-4!==removed;
      check(clique(6,4,edge)===yes); robust++;
    }
  }
  // Full-degree parity for k groups, w of them doubles.
  for(let k=2;k<=5;k++)for(let w=0;w<=k;w++){
    const group=Array.from({length:k+w},(_,i)=>i<k?i:i-k);
    let pins=0, edge=group.map((u,i)=>group.map((v,j)=>i<j&&u!==v?pins++:-1));
    if(pins>16)continue;
    let odd=0;
    for(let H=0;H<(1<<pins);H++){
      odd^=Number(clique(k+w,k,(i,j)=>edge[i][j]>=0&&(H>>edge[i][j]&1)));
    }
    check(odd===1);parity++;
  }
  // Pivot a product pair out of arbitrary affine questions, retaining graph pins.
  const dot=(a,b)=>{let v=0;for(let x=a&b;x;x&=x-1)v^=1;return v};
  for(let mask=1;mask<64;mask++)for(let x=0;x<256;x++){
    let p=31-Math.clz32(mask&-mask),b=p^1;
    let y=x&~((1<<p)|(1<<b));
    const q=mask|192;
    y|=(dot(q,y)^1)<<p;
    check(dot(q,y)===1&&((y>>p)&(y>>b)&1)===0&&(y>>6)===(x>>6));queries++;
  }
  // Reverse substitutions with dependent pivots and two graph bits.
  for(let g=0;g<4;g++)for(let code=0;code<4096;code++){
    let x=g<<6;
    for(let j=2;j>=0;j--){
      let p=2*j+((code>>(4*j))&1);
      let q=(1<<p)|(((code>>(4*j+1))&7)<<(2*j+2))|128;
      x|=dot(q,x)<<p;
    }
    for(let j=0;j<3;j++){
      let p=2*j+((code>>(4*j))&1);
      let q=(1<<p)|(((code>>(4*j+1))&7)<<(2*j+2))|128;
      check(dot(q,x)===0&&((x>>(2*j))&3)!==3);
    }
    paths++;
  }
  // One literal l=2 frame with the specified balanced count. Test all masks.
  function emit(H,D){
    const sites=[],masks=[],sums=[],out=[];
    const direct=i=>Array.isArray(i)?i:[0,i,i];
    function site(f,s=0,u=0,v=0,z=0,r=0){
      sites.push([f,s,...direct(u),...direct(v),...direct(z),...direct(r)]);
      return sites.length;
    }
    const one=site(0);
    const and=(a,b)=>site(2,0,a,b), xor=(a,b)=>site(2,0,a,a,0,b);
    const neg=a=>site(0,0,a,a);
    const h=H.map(x=>and(x,x)),nh=h.map(neg),d=D.map(x=>and(x,x));
    function pair(x,y,z,w){return site(15,x,z,[x,w,y],[z,x,w]);}
    for(let i=0;i<24;i+=6){
      sums.push(pair(...d.slice(i,i+4)),pair(...d.slice(i+2,i+6)));
    }
    for(let j=0;j<6;j++)masks.push(site(15,0,0,0,0,[sites.length+1,0,one]));
    function add(a,b){
      let c=0,res=[];
      for(let i=0;i<a.length;i++){
        const x=xor(a[i],b[i]);
        res.push(xor(x,c)); c=xor(and(a[i],b[i]),and(x,c));
      }
      return res.concat(c);
    }
    const word=i=>[xor(masks[i],masks[i+1]),and(masks[i],masks[i+1])];
    let cnt=add(add(word(0),word(2)),add([masks[4],0],[masks[5],0]));
    let ok=one;
    cnt.forEach((a,i)=>{ok=and(ok,i===2?a:neg(a))});
    const no=neg(ok);
    site(0,0,sites.length+1,no);
    for(let j=1,e=0;j<6;j++)for(let i=0;i<j;i++,e++){
      function guard(L,T){site(16,0,[masks[i],0,sites.length+1],[masks[j],0,L],T,one)}
      if(i<4&&j>=4){
        let t=6*(2*(i>>1)+j-4)+2*(i%2),x=d[t],y=d[t+1];
        guard(nh[e],[x,one,0]);guard(nh[e],[y,one,0]);guard(h[e],[x,0,y]);
      }else guard(nh[e],one);
    }
    const m=sites.length,w=Math.ceil(Math.log2(m+1));
    const binary=(v,k)=>v.toString(2).padStart(k,"0");
    const raw="1".repeat(m)+"0"+sites.map(row=>row.map((v,i)=>binary(v,i?w:5)).join("")).join("");
    check(raw.length===m+1+m*(5+13*w));
    let pos=raw.indexOf("0")+1;
    const get=k=>{let v=parseInt(raw.slice(pos,pos+k),2);pos+=k;return v};
    for(let i=1;i<=m;i++){
      const row=[get(5),...Array.from({length:13},()=>get(w))];
      check(row.slice(1).every(x=>x<=m)&&row[12]<i&&row[13]<i);out.push(row);
    }
    check(pos===raw.length);
    return {out,masks,sums};
  }
  let serial=0,accepted=0;
  for(let seed=0;seed<96;seed++){
    const data=Array.from({length:39},(_,j)=>((seed*31337+(j+3)*9173)>>>((seed+j)%15))&1);
    const D=data.slice(15),H=data.slice(0,15);
    if(seed===0){H.fill(1);D.fill(0)}
    const {out,masks,sums}=emit(H,D);
    for(let mask=0;mask<64;mask++){
      const a=[0];let valid=true;
      for(const [f,s,...p] of out){
        const i=a.length,k=masks.indexOf(i);
        const choices=[0,1].filter(v=>{
          if(k>=0&&v!==(mask>>k&1))return false;
          a[i]=v;
          const read=j=>a[p[j+1+a[p[j]]]];
          return v===gate(f,a[s],read(0),read(3),read(6),read(9));
        });
        if(!choices.length){valid=false;break}
        check(choices.length===1);a[i]=choices[0];
      }
      let truth=mask.toString(2).split("1").length===5;
      for(let j=1,e=0;j<6;j++)for(let i=0;i<j;i++,e++){
        let v=H[e];
        if(i<4&&j>=4){const p=6*(2*(i>>1)+j-4)+2*(i%2);v^=D[p]&D[p+1]}
        if((mask>>i&mask>>j&1)&&!v)truth=false;
      }
      check(valid===truth);serial++;
      if(valid){
        accepted++;
        sums.forEach((s,k)=>{const p=6*(k>>1)+2*(k%2);
          check(a[s]===((D[p]&D[p+1])^(D[p+2]&D[p+3])))});
      }
    }
  }
  console.log({serial,accepted,local,robust,queries,parity,paths});
})();