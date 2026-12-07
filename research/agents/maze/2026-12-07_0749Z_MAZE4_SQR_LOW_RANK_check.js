function rankcheck(){
 let seed=123456789,checks=0,sat=0;
 const rng=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n;};
 const pop=x=>{let r=0;for(;x;x&=x-1)r++;return r;};
 const assert=b=>{checks++;if(!b)throw Error("rank degree check");};
 for(let t=0;t<1200;t++){
   const v=3+rng(7),r=1+rng(3),m=1<<v,d=Math.min(v,3*r);
   const mon=Array.from({length:m},(_,i)=>i).filter(i=>pop(i)<=3);
   const eq=Array.from({length:r},()=>Array.from({length:1+rng(12)},()=>mon[rng(mon.length)]));
   let count=0,low=false;
   for(let x=0;x<m;x++)if(eq.every(g=>g.reduce((b,a)=>b^Number((a&x)===a),0)===0)){count++;if(pop(x)<=d)low=true;}
   assert((count>0)===low);if(count){sat++;assert(count>=2**(v-d));}
 }
 for(let r=1;r<=5;r++){const v=3*r,m=1<<v;let ct=0;for(let x=0;x<m;x++){let ok=true;for(let i=0;i<r;i++)ok&&=((x>>(3*i))&7)===7;if(ok)ct++;}assert(ct===1);}
 return {checks,satisfiable_cases:sat,total_cases:1200,seed:123456789};
}
console.log(rankcheck());
