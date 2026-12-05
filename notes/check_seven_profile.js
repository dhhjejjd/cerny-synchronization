// Independent arithmetic check: paths in a weighted graph of size/stage types.
const choose2=s=>s*(s-1)/2, choose3=s=>s*(s-1)*(s-2)/6;
const minSize=7, checked=new Set();
let smallestMargin=Infinity, tightest;
function verify(sizes) {
  const key=sizes.slice().sort((a,b)=>a-b).join(',');
  if(checked.has(key)) return;
  checked.add(key);
  const m=sizes.length, n=sizes.reduce((a,b)=>a+b,0), k=minSize;
  const kernel=sizes.reduce((sum,s)=>{
    const parts=Array.from({length:k},(_,i)=>Math.floor((s+i)/k));
    return sum+parts.reduce((v,z)=>v+choose2(z),0);
  },0);
  const cap=h=> Math.min(n-k+1, m-1+Math.max(m-1,n-k-h*(m-1)+1));
  const edges=[];
  const X=s=>2*s, A=s=>2*s+1;
  for(let s=2;s<=k;s++){
    edges.push([X(s),A(s),0],[A(s),X(s),m-1]);
    const raw=sizes.reduce((v,z)=>v+choose2(z-s+2),0)-Math.max(0,kernel-m+1);
    edges.push([A(s),A(s-1),raw],[X(s),X(s-1),cap(s-1)*choose2(k-s+2)]);
    for(let h=1;h<s;h++){
      const drop=k-h, steps=h===1?36:(drop<=3?drop*drop:choose3(drop+2));
      edges.push([X(s),X(h),cap(h)*steps]);
    }
  }
  edges.push([X(k),X(1),Math.max(32*cap(1),36*cap(5))]);
  const dist=Array(2*k+2).fill(Infinity); dist[X(k)]=0;
  for(let pass=0;pass<dist.length;pass++){
    for(const [a,b,c] of edges) dist[b]=Math.min(dist[b],dist[a]+c);
  }
  const base=(m-1)**2;
  const bound=Math.min(base+sizes.reduce((v,s)=>v+choose3(s+1),0),
                       base+m-1+Math.min(dist[X(1)],dist[A(1)]));
  const margin=(n-1)**2-bound;
  if(margin<0) throw Error(key);
  if(margin<smallestMargin){smallestMargin=margin;tightest=key;}
}
function distribute(parts,left){
  if(left===0){verify(parts);return;}
  for(let i=1;i<parts.length;i++){
    parts[i]++;
    expand(parts,left-1,i);
    parts[i]--;
  }
}
function expand(parts,left,index){
  if(!left){verify(parts);return;}
  for(let i=index;i<parts.length;i++){
    parts[i]++; expand(parts,left-1,i); parts[i]--;
  }
}
for(let m=2;m<=6;m++)
  for(let extra=0;extra<=36-6*m;extra++) distribute(Array(m).fill(7),extra);
console.log({profiles:checked.size,smallestMargin,tightest});
