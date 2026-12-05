/* Ordered letter tables weighted by conjugacy orbit of first letter.
   Number of unordered pairs including equality is (ordered+diagonal)/2. */
const n=Number(process.argv[2]||5), N=2**n, full=N-1, tables=n**n;
const maps=[], images=[], permutations=[], visited=new Set();
const pop=Array.from({length:N},(_,s)=>s.toString(2).replaceAll('0','').length);
const pairs=pop.map((v,s)=>v===2?s:0).filter(Boolean);
for(let i=0;i<tables;i++){
  const f=Array.from({length:n},(_,q)=>Math.floor(i/n**q)%n);
  const t=new Uint8Array(N);
  for(let s=1;s<N;s++){const bit=s&-s;t[s]=t[s^bit]|1<<f[31-Math.clz32(bit)];}
  maps.push(f);images.push(t);if(t[full]===full)permutations.push(f);
}
const hist={}, diag={}, head=new Int16Array(N),next=new Int16Array(2*N),queue=new Uint8Array(N),d=new Int16Array(N);
let worst=0, example, reps=0;
for(let i=0;i<tables;i++){
 if(visited.has(i))continue;
 const orbit=new Set(permutations.map(p=>maps[i].reduce((x,v,k)=>x+p[v]*n**p[k],0)));
 for(const id of orbit)visited.add(id);
 reps++;
 const a=images[i];
 for(let j=0;j<tables;j++){
  const b=images[j];head.fill(-1);d.fill(-1);
  for(let s=1;s<N;s++){
   next[2*s]=head[a[s]];head[a[s]]=2*s;
   next[2*s+1]=head[b[s]];head[b[s]]=2*s+1;
  }
  let end=0;
  for(let q=0;q<n;q++){queue[end++]=1<<q;d[1<<q]=0;}
  for(let k=0;k<end;k++)for(let e=head[queue[k]];e>=0;e=next[e]){
   const t=e>>1;if(d[t]<0){d[t]=1+d[queue[k]];queue[end++]=t;}
  }
  if(d[full]<0)continue;
  const memo=[];
  function follow(p,s,slack){
   if(pop[p]===1)return G(s);
   let best=Infinity;
   for(const x of [a,b]){
    const fee=1+d[x[p]]-d[p];
    if(fee<=slack)best=Math.min(best,fee+follow(x[p],x[s],slack-fee));
   }
   return best;
  }
  function G(s){
   if(pop[s]===1)return 0;
   if(memo[s]!==undefined)return memo[s];
   let v=Infinity;
   for(const p of pairs)if((p&s)===p && d[p]<v){
    v=Math.min(v,d[p]+follow(p,s,1));
    if(v===d[s])break;
   }
   return memo[s]=v;
  }
  const val=G(full),key=d[full]+','+val;
  hist[key]=(hist[key]||0)+orbit.size;
  if(i===j)diag[key]=(diag[key]||0)+orbit.size;
  if(val-d[full]>worst){worst=val-d[full];example={a:maps[i],b:maps[j],L:d[full],G:val};}
 }
}
let sync=0,strict=0,over=0,maxG=0;
for(const key in hist){
 hist[key]=(hist[key]+(diag[key]||0))/2;
 if(!Number.isInteger(hist[key]))throw Error('bad orbit weights');
 let [L,g]=key.split(',').map(Number);sync+=hist[key];
 if(g>L)strict+=hist[key];if(g>(n-1)**2)over+=hist[key];maxG=Math.max(maxG,g);
}
console.log(JSON.stringify({n,reps,total:tables*(tables+1)/2,sync,strict,over,maxG,worst,example,hist}));
