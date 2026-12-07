// Exact first-crossing path checks; run with node.
let checks=0, pairChecks=0, flowChecks=0;
const n=4, base=8; // 2 letter groups, initial bit, operation
for(let k=0;k<base**n;k++){
 let a=k, doors=[];
 for(let i=0;i<n;i++){const v=a%base;a=Math.floor(a/base);doors.push([v>>2,(v>>1)&1,v&1]);}
 for(let mask=0;mask<1<<n;mask++){
   let bits=doors.map(d=>d[1]), locked=[false,false], legal=true;
   for(let i=0;i<n;i++)if(mask>>i&1){
     if(!bits[i]){legal=false;break;}
     let [g,b,u]=doors[i];
     if(!locked[g]){locked[g]=true;for(let j=0;j<n;j++)if(j!==i&&doors[j][0]===g)bits[j]=u;}
     bits[i]=0;
   }
   let count=0;
   for(let G=0;G<4;G++){
     let seen=[0,0], valid=true;
     for(let i=0;i<n;i++){let [g,b,u]=doors[i],x=mask>>i&1,B=G>>g&1;
       if(x&&(!seen[g]?(!b||B!==u):!B))valid=false;
       seen[g]|=x;
     }
     for(let g=0;g<2;g++)if(!seen[g]&&(G>>g&1))valid=false;
     count+=+valid;
   }
   if(count!==+legal)throw Error('commitment mismatch');
   checks++;
 }
}
const edges=[[0,2],[1,2],[2,3],[3,4],[3,5],[4,6],[5,6],[6,7],[7,8],[7,9]];
const paths=new Set();
function dfs(v,mask){if(v===8){paths.add(mask);return;}for(let i=0;i<edges.length;i++)if(edges[i][0]===v)dfs(edges[i][1],mask|(1<<i));}
dfs(0,0);dfs(1,0);
for(let mask=0;mask<1<<edges.length;mask++){
 const incoming=Array(10).fill(0),outgoing=Array(10).fill(0);
 for(let i=0;i<edges.length;i++)if(mask>>i&1){outgoing[edges[i][0]]++;incoming[edges[i][1]]++;}
 const ok=outgoing[0]+outgoing[1]===1&&incoming[8]===1&&outgoing[8]===0&&incoming[9]===0&&[2,3,4,5,6,7].every(v=>incoming[v]===outgoing[v]&&incoming[v]<=1);
 if(ok!==paths.has(mask))throw Error('flow mismatch');
 flowChecks++;
}
const legal=mask=>{let c=-1;for(let i=0;i<3;i++)if(mask>>i&1){if(c===0)return false;if(c===-1)c=[1,0,1][i];}return true;};
if(legal(6))throw Error('counterexample failed');
for(let i=0;i<3;i++){if(!legal(6^(1<<i)))throw Error('pair projection failed');pairChecks++;}
console.log(JSON.stringify({checks,flowChecks,pairChecks,discrepancies:0}));