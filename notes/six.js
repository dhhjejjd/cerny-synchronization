// Node.js, no packages. First map has strictly lower rank.
function classifySix() {
  const n = 6, full = 63, count = n ** n;
  const pop = s => s.toString(2).replace(/0/g,'').length;
  const maps = [], images = [], ranks = [];
  for (let id = 0; id < count; id++) {
    const f = Array.from({length:n}, (_,i) => Math.floor(id/n**i)%n);
    const t = new Uint8Array(64);
    for (let s=1; s<=full; s++) {
      const bit = s & -s;
      t[s] = t[s^bit] | (1 << f[31-Math.clz32(bit)]);
    }
    maps.push(f); images.push(t); ranks.push(pop(t[full]));
  }
  const perms = maps.filter((_,i) => ranks[i] === n);
  const covered = new Set(), hist = {}, byRank = {};
  const head = new Int16Array(64), next = new Int16Array(128);
  const d = new Int16Array(64), queue = new Uint8Array(64);
  let best = 0, witness;
  for (let i=0; i<count; i++) {
    const r = ranks[i];
    if (r<2 || r>4 || covered.has(i)) continue;
    const orbit = new Set(perms.map(p => maps[i].reduce(
      (id,v,k) => id + p[v]*n**p[k], 0)));
    for (const id of orbit) covered.add(id);
    const a = images[i];
    for (let j=0; j<count; j++) {
      if (ranks[j]<=r || ranks[j]===n) continue;
      const b = images[j];
      head.fill(-1); d.fill(-1);
      for (let s=1; s<=full; s++) {
        next[2*s] = head[a[s]]; head[a[s]] = 2*s;
        next[2*s+1] = head[b[s]]; head[b[s]] = 2*s+1;
      }
      let end=0;
      for (let k=0; k<n; k++) { queue[end++]=1<<k; d[1<<k]=0; }
      for (let k=0; k<end; k++) {
        const s=queue[k];
        for (let e=head[s]; e>=0; e=next[e]) {
          const t=e>>1;
          if (d[t]>=0) continue;
          d[t]=d[s]+1; queue[end++]=t;
        }
      }
      const L=d[full];
      if (L<0 || d[a[full]]!==L) continue;
      if (r<=3 && L+1>25) throw Error("rank bound");
      hist[L]=(hist[L]||0)+orbit.size;
      byRank[r]=Math.max(byRank[r]||0,L);
      if (L>best) {best=L; witness=[maps[i],maps[j]];}
    }
  }
  return {hist,byRank,best,witness};
}
console.log(classifySix());
