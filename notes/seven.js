// Exhaustive search, with the smaller-rank letter fixed up to conjugacy.
const n=7, size=128, full=size-1, count=n**n;
const img=new Uint8Array(count*size), rank=new Uint8Array(count);
const pc=new Uint8Array(size);
for(let s=1;s<size;s++) pc[s]=1+pc[s&(s-1)];
const byRank=Array.from({length:8},()=>[]), perms=[];
function decode(id){return Array.from({length:n},(_,k)=>Math.floor(id/n**k)%n);}
for(let i=0;i<count;i++){
  const f=decode(i), off=i*size;
  for(let s=1;s<size;s++){
    const k=31-Math.clz32(s&-s);
    img[off+s]=img[off+(s&(s-1))] | (1<<f[k]);
  }
  rank[i]=pc[img[off+full]];
  byRank[rank[i]].push(off);
  if(rank[i]===n) perms.push(f);
}
const covered=new Uint8Array(count), seen=new Uint32Array(size), queue=new Uint8Array(size);
let stamp=0;
function distance(start,a,b){
  stamp++;
  let read=0,end=1,depth=0;
  queue[0]=start; seen[start]=stamp;
  while(read<end){
    const limit=end;
    depth++;
    while(read<limit){
      const s=queue[read++], x=img[a+s], y=img[b+s];
      if(pc[x]===1 || pc[y]===1) return depth;
      if(seen[x]!==stamp){seen[x]=stamp;queue[end++]=x;}
      if(seen[y]!==stamp){seen[y]=stamp;queue[end++]=y;}
    }
  }
  return -1;
}
let best=0, bestCount=0, tested=0, reps=0;
for(let i=0;i<count;i++){
  const r=rank[i];
  if(r<2 || r>5 || covered[i]) continue;
  const f=decode(i), a=i*size, A=img[a+full];
  let weight=0;
  for(const p of perms){
    let j=0;
    for(let k=0;k<n;k++) j+=p[f[k]]*n**p[k];
    if(!covered[j]){covered[j]=1;weight++;}
  }
  reps++;
  for(let h=r+1;h<n;h++) for(const b of byRank[h]){
    const B=img[b+full];
    if((A&B)===A) continue;
    tested++;
    const da=distance(A,a,b);
    if(da<best || da<0 || distance(B,a,b)!==da-1) continue;
    if(da>best){
      best=da;bestCount=0;
      console.log(JSON.stringify({best,f,g:decode(b/size)}));
    }
    bestCount+=weight;
  }
}
console.log({best,bestCount,reps,tested,stamp});
