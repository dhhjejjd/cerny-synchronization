"""Finite regression for prime-power.md. No numerical Fourier transforms."""
from collections import Counter, deque
from itertools import product

def test(n,p,extra):
    Q=range(n)
    letters=[[(-x)%n for x in Q],[(1-x)%n for x in Q],*extra]
    def orders(v):
        d=p
        while d<=n:
            a=[sum(v[i::d]) for i in range(d)]
            if any(a[i]!=a[(i+d//p)%d] for i in range(d)):
                yield d
            d*=p
    active=set()
    inv=[]
    for f in letters:
        active.update(orders([f.count(i)-1 for i in Q]))
        bits=[0]*n
        for x,y in enumerate(f): bits[y]|=1<<x
        tab=[0]
        for b in bits: tab.extend([z|b for z in tab])
        inv.append(tab)
    full=(1<<n)-1
    # Exact reverse search from all singletons for the reset threshold.
    dist={1<<i:0 for i in Q}
    queue=deque(dist)
    while queue and full not in dist:
        s=queue.popleft()
        for tab in inv:
            v=tab[s]
            if v not in dist:
                dist[v]=dist[s]+1
                queue.append(v)
    if full not in dist: return
    assert dist[full]<=(n-1)**2
    missing=set(orders([1]+[0]*(n-1)))-active
    m=max(missing,default=1)
    case=('inactive' if n not in active else 'all' if not missing else
          'mixed' if min(active)<m else 'split')
    counts[case]+=1
    for s in range(1,full):
        k=s.bit_count()
        limit=n
        if case=='inactive':
            limit=n//p if k%p else n+n//p-1
        if case=='mixed':
            limit=n-m+m//p if k%p else n+m//p-1
        # Exact minimum expansion length, independent of the proof.
        seen={s}
        queue=deque([(s,0)])
        while queue:
            u,length=queue.popleft()
            if u.bit_count()>k: break
            for tab in inv:
                v=tab[u]
                if v not in seen:
                    seen.add(v)
                    queue.append((v,length+1))
        assert u.bit_count()>k and length<=limit,(n,active,s,length,limit)
        checks[case]+=1

counts,checks=Counter(),Counter()
for f in product(range(4),repeat=4):
    test(4,2,[f])
for n,p in [(8,2),(9,3),(16,2)]:
    # Adjacent swap plus rotations generates every permutation.
    swap=[1,0,*range(2,n)]
    fs=[]
    d=p
    while d<=n:
        fs.append([x-d//p if x%d==d//p else x for x in range(n)])
        d*=p
    for mask in range(1,1<<len(fs)):
        test(n,p,[swap]+[f for j,f in enumerate(fs) if mask>>j&1])
assert set(counts)=={'all','inactive','mixed','split'}
print('Synchronizing automata:',counts)
print('Target checks:',checks)
