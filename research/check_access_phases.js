// node research/check_access_phases.js
"use strict";
(() => {
  function check(v){ if(!v) throw Error("failed"); }
  let layouts=0,instances=0,weighted=0,fixed=0,phases=0;
  // Four chains, each with m quartets. States 0 before,1 chosen,2 after,3 disabled.
  for (const m of [1,2,3,4]){
    const allowed=(a,b)=>a===0?(b===0||b===1):(a===1||a===2)&&b===2;
    const words=[];
    for(let z=0;z<4**m;z++){
      const a=Array.from({length:m},(_,i)=>(z>>(2*i))&3);
      if(a.includes(3)||a[0]===2||a[m-1]===0||a.some((v,i)=>i&&!allowed(a[i-1],v)))continue;
      check(a.filter(v=>v===1).length===1);words.push(a);
    }
    check(words.length===m);
    const loc=[];
    for(const a of words)for(const b of words)for(const c of words)for(const d of words){
      if(a.some((v,i)=>(v===1)!==(c[i]===1))||b.some((v,i)=>(v===1)!==(d[i]===1)))continue;
      loc.push([a.indexOf(1)*m+b.indexOf(1),c.indexOf(1)*m+d.indexOf(1)]);
      layouts++;
    }
    check(loc.length===m*m && loc.every(([i,j])=>i===j));
    if(m<=3)for(let x=0;x<2**(m*m);x++)for(let y=0;y<2**(m*m);y++){
      const valid=loc.some(([i,j])=>((x>>i)&1)&&((y>>j)&1));
      check(valid===!!(x&y));instances++;
    }
  }
  // For a tiny example enumerate every split of 4 quartets and every phase coloring.
  const edges=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
  for(let seed=0;seed<256;seed++){
    const sets=edges.map((_,i)=>(seed*(i+5)+i*i+1)%16);
    for(let i=0;i<6;i++){
      const j=5-i;
      let count=0;
      for(let c=0;c<16;c++)count+=Number((sets[i]&c)===sets[i]&&!(sets[j]&c));
      const bits=x=>x.toString(2).split('1').length-1;
      check(count===((sets[i]&sets[j])?0:2**(4-bits(sets[i])-bits(sets[j]))));
      phases++;
    }
  }
  // Fixed graphs under the two binary tree groups.
  const pop=x=>x?1+pop(x&(x-1)):0;
  for(let e=1;e<=9;e++){
    let count=0;
    for(let a=0;a<2**(e+1);a++)for(let b=0;b<2**e;b++){
      let x=2**pop(a),y=2**pop(b),t=2**(e+1);
      count+=Number(Math.max(x,y)>=t)+Number(x+y>=t);
    }
    check(count===2**(e+1)+e+1);fixed++;
  }
  // Direct parity over ALL active graphs at l=2.
  let triangles=0;
  for(let z=0;z<32768;z++){
    let yes=false;
    for(let w=0;w<64;w++)if(pop(w)===4){
      let ok=true;
      for(let j=1;j<6;j++)for(let i=0;i<j;i++)
        if((w>>i&w>>j&1)&&!(z>>(j*(j-1)/2+i)&1))ok=false;
      if(ok){yes=true;break;}
    }
    triangles+=Number(yes);weighted++;
  }
  check(triangles%2===0);
  console.log({layouts,instances,phases,fixed,weighted,yesAtSideTwo:triangles});
})();
