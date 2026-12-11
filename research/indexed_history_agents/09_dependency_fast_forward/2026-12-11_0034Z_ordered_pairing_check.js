// Exhaustive finite S3 control; not a general proof checker. Node.js 18+.
function testOrderedPairing(){
  const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
  const id=0;
  const mul=(a,b)=>perms.findIndex(p=>p.every((x,i)=>x===perms[a][perms[b][i]]));
  const inv=a=>perms.findIndex((_,b)=>mul(a,b)===id);
  const commute=(a,b)=>mul(a,b)===mul(b,a);
  function matchings(xs){
    if(!xs.length)return [[]];
    const a=xs[0],out=[];
    for(let i=1;i<xs.length;i++){
      const b=xs[i],rest=xs.slice(1).filter(x=>x!==b);
      for(const m of matchings(rest))out.push([[a,b],...m]);
    }
    return out;
  }
  const cross=([a,b],[c,d])=>(a<c&&c<b&&b<d)||(c<a&&a<d&&d<b);
  let matchCount=0,assignments=0,passes=0,failedNonidentity=0,failedIdentity=0,discrepancies=0;
  for(let n=1;n<=4;n++){
    for(const m of matchings(Array.from({length:2*n},(_,i)=>i))){
      matchCount++;
      const pairs=[];
      for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(cross(m[i],m[j]))pairs.push([i,j]);
      for(let a=0;a<6**n;a++){
        let t=a;const values=m.map(()=>{const g=t%6;t=Math.floor(t/6);return g;});
        const word=Array(2*n).fill(id);
        for(let i=0;i<n;i++){word[m[i][0]]=values[i];word[m[i][1]]=inv(values[i]);}
        const product=word.reduce((x,g)=>mul(x,g),id);
        const good=pairs.every(([i,j])=>commute(values[i],values[j]));
        assignments++;
        if(good){passes++;if(product!==id)discrepancies++;}
        else if(product===id)failedIdentity++;else failedNonidentity++;
      }
    }
  }
  if(discrepancies)throw Error("pairing criterion failed");
  return {matchCount,assignments,passes,failedIdentity,failedNonidentity,discrepancies};
}
console.log(JSON.stringify(testOrderedPairing(),null,2));
