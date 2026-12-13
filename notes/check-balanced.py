"""Exact small-instance tests for balanced prime cycles. Python 3.10+."""
from itertools import product
from heapq import heappush, heappop
from random import Random


def sync(a,fs):
    n=len(a)
    seen={(i,i) for i in range(n)}
    q=list(seen)
    for x,y in q:
        for f in [a]+fs:
            for i in range(n):
                if f[i]==x:
                    for j in range(n):
                        if f[j]==y:
                            e=tuple(sorted((i,j)))
                            if e not in seen:
                                seen.add(e)
                                q.append(e)
    return len(seen)==n*(n+1)//2
def shifts(lengths):
    off=0
    a=[]
    for l in lengths:
        a.extend(off+(i+1)%l for i in range(l))
        off+=l
    return a
def act(d,f):
    U=[0]*len(d)
    for i,v in enumerate(d):U[f[i]]+=v
    return tuple(U)


def verify(p,s,fs,H,full):
    m=s*p
    a=shifts([p]*s)
    if not sync(a,fs):
        return False
    totals=[tuple(sum(x//p==i for x in f) for i in range(s)) for f in fs]
    assert all(sum(r[i] for r in totals)==len(fs)*p for i in range(s))
    if full:
        assert set(totals)=={tuple(m if i==j else 0 for i in range(s)) for j in range(s)}
    assert H==0 or full or s==2
    nmask=1<<m
    W=[(a,1)]+[(f,H+1) for f in fs]
    # Reverse edges of the inverse graph, with actual word lengths.
    back=[[] for _ in range(nmask)]
    for x in range(nmask):
        for f,c in W:
            y=sum(1<<i for i,j in enumerate(f) if x>>j&1)
            back[y].append((x,c))
    inf=10**9
    def dists(source):
        D=[inf]*nmask
        Q=[]
        for y in source:
            D[y]=0
            heappush(Q,(0,y))
        while Q:
            d,y=heappop(Q)
            if d>D[y]:
                continue
            for x,c in back[y]:
                if d+c<D[x]:
                    D[x]=d+c
                    heappush(Q,(d+c,x))
        return D
    costs=[]
    for k in range(2,m):
        D=dists(x for x in range(nmask) if x.bit_count()>k)
        price=max(D[x] for x in range(nmask) if x.bit_count()==k)
        if H==0:
            assert price<=m
        if full:
            assert price<=p+H+(s*(p+H-1) if k%s==0 else 0)
        costs.append(price)
    upper=2*H+1+sum(costs)
    D=dists([nmask-1])
    exact=H+min(D[1<<i] for i in range(m))
    assert exact<=upper<=(m+H-1)**2
    return True


if __name__=='__main__':
    rng=Random(82)
    for p,s,H,kind,num in [(2,2,0,'single',0),(3,2,1,'single',60),
                            (5,2,5,'single',30),(3,3,0,'single',30),
                            (3,3,3,'full',25),(2,4,4,'full',25),
                            (3,2,5,'mixed',60)]:
        m=p*s
        count=0
        if not num:
            letters=[f for f in product(range(m),repeat=m)
                     if sum(x<p for x in f)==p]
            for f in letters:
                ok=True
                for h in (0,1,3):
                    ok &= verify(p,s,[f],h,False)
                count+=ok
        else:
            for _ in range(num):
                if kind=='full':
                    fs=[rng.choices(range(i*p,(i+1)*p),k=m) for i in range(s)]
                else:
                    f=[rng.randrange(m) for _ in range(m)]
                    if kind=='single':
                        f=[j*p+rng.randrange(p) for j in range(s) for _ in range(p)]
                        rng.shuffle(f)
                    fs=[f] if kind=='single' else [f,[(x+p)%m for x in f]]
                count+=verify(p,s,fs,H,kind=='full')
        print(p,s,H,kind,count)
