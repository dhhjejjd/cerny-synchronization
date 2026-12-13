"""Exact inverse distances. Run with Python 3.10 or newer."""
from collections import Counter,deque
from itertools import combinations,product

def profile(A):
    n=len(A[0])
    full=(1<<n)-1
    masks=range(1,full)
    pre=[[] for _ in range(full+1)]
    for f in A:
        for S in masks:
            T=sum(1<<i for i,y in enumerate(f) if S>>y&1)
            pre[T].append(S)
    def dist(seeds):
        D=dict.fromkeys(seeds,0)
        q=deque(D)
        while q:
            last=q.popleft()
            for x in pre[last]:
                if x not in D:
                    D[x]=1+D[last]
                    q.append(x)
        return D
    reset=dist([full])
    if len(reset)!=full: return None
    J,E={},{}
    for k in range(1,n):
        a=dist(x for x in range(full+1) if x.bit_count()!=k)
        b=dist(x for x in range(full+1) if x.bit_count()>k)
        for x in masks:
            if x.bit_count()==k: J[x],E[x]=a[x],b[x]
    rt=min(reset[1<<i] for i in range(n))
    savings=0
    for k in range(1,n):
        B=[x for x in masks if x.bit_count()==k]
        h=max(J[x] for x in B)
        assert h<=n-1
        delay=[max(E[x]-j for x in B if J[x]==j) for j in range(1,h+1)]
        assert delay==sorted(delay,reverse=True)
        if k>=2: savings+=max(E[x] for x in B)
    assert rt<=1+savings
    h=max(J.values())
    delay=[max(E[x]-j for x in masks if J[x]==j) for j in range(1,h+1)]
    assert delay==sorted(delay,reverse=True)
    envelope=0
    bound=1
    for i,e in enumerate(delay,1):
        nxt=max(envelope,i+e)
        sizes={x.bit_count() for x in masks if J[x]>=i and x.bit_count()>=2}
        bound+=(nxt-envelope)*len(sizes)
        envelope=nxt
    assert 1+savings<=bound
    for t in range(2,h+1):
        d=delay[0]+1
        assert max(E.values())<=max(d+t-2,h+delay[t-1])
    return h,delay,rt,E

def family(m):
    n=2*m+1
    g=[(i+1)%(2*m) for i in range(2*m)]+[2*m]
    f=list(range(n))
    f[0],f[m],f[1],f[m+1]=m+1,1,0,0
    f[2],f[2*m]=2*m,2
    return f,g

if __name__=='__main__':
    for n in range(2,5):
        C=Counter()
        for A in combinations(product(range(n),repeat=n),2):
            ans=profile(A)
            if ans:
                h,L,_,_=ans
                C['total']+=1
                C['strict']+=L[0]>L[-1]
                C['second zero']+=h>=2 and L[0]>0 and L[1]==0
        print(n,C)
    for m in range(4,8):
        h,L,rt,E=profile(family(m))
        assert L[0]==m and not any(L[1:])
        assert E[1<<m]==m+1
        assert E[3<<(m-1)]>=m
        assert h==m+3 and rt<=2*m*m+m+6
        print(m,h,L,rt)
    for m in range(4,101):
        f,g=family(m)
        n=len(f)
        assert Counter(f)==Counter(range(n))+Counter({0:1})-Counter({m:1})
        assert (f[0],f[m])==(g[m],g[0])
        x,y=0,m
        for j in range(m):
            assert (x,y)==(j,m+j)
            x,y=g[x],g[y]
        assert (x,y)==(m,0)
        x,y=f[2],f[m+2]
        assert x==2*m
        assert {(y+j)%(2*m)%m for j in range(m)}==set(range(m))
    print('97 structural checks')


