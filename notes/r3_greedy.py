"""Full labelled binary scan n<=4. Unordered letter actions with repetition."""
from itertools import product, combinations_with_replacement
from collections import deque
from functools import lru_cache


def scan(n):
    q=(1<<n)-1
    maps=list(product(range(n),repeat=n))
    images=[]
    for f in maps:
        t=[0]*(q+1)
        for s in range(1,q+1):
            bit=s&-s
            t[s]=t[s-bit]|1<<f[bit.bit_length()-1]
        images.append(t)
    counts=[0]*4; example=None; peak=0
    pairs=[s for s in range(1,q+1) if s.bit_count()==2]
    for i,j in combinations_with_replacement(range(len(maps)),2):
        counts[0]+=1
        ts=(images[i],images[j])
        rev=[[] for _ in range(q+1)]
        for s in range(1,q+1):
            for t in ts:rev[t[s]].append(s)
        todo=deque(1<<i for i in range(n)); ds={s:0 for s in todo}
        while todo:
            v=todo.popleft()
            for s in rev[v]:
                if s not in ds:
                    ds[s]=1+ds[v];todo.append(s)
        if q not in ds:continue
        counts[1]+=1
        @lru_cache(None)
        def G(s):
            if s.bit_count()==1:return 0
            return min(ds[p]+follow(p,s) for p in pairs if s&p==p)
        @lru_cache(None)
        def follow(p,s):
            if ds[p]==0:return G(s)
            return min(follow(t[p],t[s]) for t in ts if ds[t[p]]+1==ds[p])
        val=G(q)
        assert val>=ds[q]
        counts[2]+=val>ds[q]
        counts[3]+=val>(n-1)**2
        peak=max(peak,val)
        if val>ds[q] and example is None:
            example=(maps[i],maps[j],ds[q],val)
        G.cache_clear();follow.cache_clear()
    print(n,counts,'maxG',peak,'first',example)

if __name__=='__main__':
    for n in range(2,5):scan(n)
