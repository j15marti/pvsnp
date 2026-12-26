// node check_crossing_context.js
(function(){
function check(x){if(!x)throw Error('failed check')}
function bit(x,i){return (x>>>i)&1}
// Cheap rank-one vector on first side and the row of the costly permutation.
function cheap(col,a){return col?+(a===1||a===2):+(a===0||a===3)}
function expensive(col,a,b){return +(b===(col?a:3-a))}
function omit(col){return col?2:3}
// Basis symbol 4 = cheap. Remaining symbols are coordinate vectors except omit.
function coeff(col,s,b){
 const o=omit(col),p=expensive(col,o,b)
 return s===4?p:expensive(col,s,b)^(cheap(col,s)&p)
}
function cut(col,a,b,w){
 const limit=(w-(col?1:0))>>1
 let c=0
 for(let i=0;i<w;i++){
   const x=bit(a,i)+2*bit(a,i+w)
   if(!cheap(col,x)) c++
 }
 // Enumerate only basis words nonzero on this first side.
 function visit(i,cost,poly){
   if(cost>limit)return 0
   if(i===w)return poly.reduce((a,b)=>a^b,0)
   const x=bit(a,i)+2*bit(a,i+w),y=bit(b,i)+2*bit(b,i+w)
   let total=0
   for(const s of [4,x]){
     if(s===omit(col)||(s===4&&!cheap(col,x)))continue
     const f=+(s===4)&cheap(col,y),g=coeff(col,s,y)
     const next=poly.map((v,j)=>(v&f)^((j?poly[j-1]:0)&g))
     total+=visit(i+1,cost+ +(s!==4),next)
   }
   return total
 }
 if(c>limit)return 0
 return visit(0,0,Array.from({length:limit+1},(_,i)=>+(i===0)))
}
function multiplicity(x,y,u,v,w){
 return cut(false,x+(y<<w),u+(v<<w),w)+cut(true,x+(u<<w),y+(v<<w),w)
}
for(const col of [false,true])for(let a=0;a<4;a++)for(let b=0;b<4;b++){
 let val=0
 for(let s=0;s<=4;s++)if(s!==omit(col))
   val^=(s===4?cheap(col,a):+(a===s))&coeff(col,s,b)
 check(val===expensive(col,a,b))
}
let exhaustive=0
for(let w=1;w<=3;w++){
 const q=1<<w
 for(let x=0;x<q;x++)for(let y=0;y<q;y++)for(let u=0;u<q;u++)for(let v=0;v<q;v++){
   check((multiplicity(x,y,u,v,w)&1)===+(x===v&&y===u));exhaustive++
 }
}
// w=8. Row all-cheap basis word, first side (0,0). Its only
// possible nonzero second sides have u=v.
let allCheap=0,falseHits=0,min=Infinity
for(let u=0;u<256;u++){
 let poly=[1,0,0,0,0]
 for(let i=0;i<8;i++)if(!bit(u,i))for(let j=4;j>0;j--)poly[j]^=poly[j-1]
 if(!poly.reduce((a,b)=>a^b,0))continue
 allCheap++
 const m=multiplicity(0,0,u,u,8)
 check((m&1)===+(u===0))
 if(u){check(m>=2);min=Math.min(min,m);falseHits++}
}
check(allCheap===94&&falseHits===93)
let surviving=0,least=Infinity
for(let u=1;u<256;u++){
 const r=cut(false,0,u+(u<<8),8),c=cut(true,u<<8,u<<8,8)
 check((r&1)===(c&1))
 if(r&1){surviving++;least=Math.min(least,r+c)}
}
check(surviving===93)
function bound(w,k){let a=1,t=1;for(let i=1;i<=k;i++){a=a*(w-i+1)*3/i;t+=a}return t}
console.log({exhaustive,allCheap,falseHits,min,surviving,least,row:bound(8,4),column:bound(8,3)})
})()
