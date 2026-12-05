// Test a putative diameter bound on intransitive nine-point permutation actions.
// Deterministic sample, not an exhaustive list of permutation groups.
let seed=905;
function random(n){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return Math.floor(seed*n/4294967296);}
function shuffle(a){for(let i=a.length-1;i;i--){let j=random(i+1);[a[i],a[j]]=[a[j],a[i]];}return a;}
function diameter(fs,weights){
  const N=1<<9, actions=fs.map(f=>{
    let a=new Uint16Array(N);
    for(let s=1;s<N;s++){const bit=s&-s;a[s]=a[s-bit]|1<<f[31-Math.clz32(bit)];}return a;
  });
  let best=0,arg=[];
  for(let start=1;start<N;start++){
    // Complementation commutes with every letter.
    if(start>(N-1-start))continue;
    let dist=new Int16Array(N).fill(-1),front=[[start]];dist[start]=0;
    for(let h=0;h<front.length;h++)for(const q of front[h]||[]){
      if(dist[q]!==h)continue;
      if(h>best){best=h;arg=[start,q];}
      for(let a=0;a<fs.length;a++){
        let u=actions[a][q],c=h+weights[a];if(dist[u]===-1||dist[u]>c){
          dist[u]=c;(front[c]??=[]).push(u);
        }
      }
    }
  }
  return {best,arg};
}
let record=0,answer;const counts={};const runs=Number(process.argv[2]||1500);
for(let t=0;t<runs;t++){
  let cut=1+t%4;
  let generator=()=>shuffle([...Array(cut).keys()]).concat(shuffle(Array.from({length:9-cut},(_,i)=>cut+i)));
  let fs=[generator(),generator()];
  let {best,arg}=diameter(fs,[1,2]);counts[best]=(counts[best]||0)+1;
  if(best>record){record=best;answer={cut,fs,weights:[1,2],best,arg};}
}
console.log(JSON.stringify({runs,record,answer,counts}));
