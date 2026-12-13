"""Python 3.10+. Exact integer tests, with assertions enabled."""

from collections import deque
from random import Random

def push(x,f):
    y=[0]*len(x)
    for i,j in enumerate(f):
        y[j]+=x[i]
    return y

def average_test(F,m,P,rows):
    n=len(P)
    x=[int(i<m) for i in range(n)]
    for j in range(1,n+1):
        x=list(map(sum,zip(*(push(x,f) for f in F))))
        y=push(x,P)
        if any(sum(y[i] for i in row)!=len(row)*len(F)**j for row in rows):
            return False
    return True

def distances(F,start):
    D={start:0}
    q=deque([start])
    while q:
        S=q.popleft()
        for f in F:
            T=frozenset(f[i] for i in S)
            if T not in D:
                D[T]=D[S]+1
                q.append(T)
    return D

def verify(F,m,P,H):
    n=len(P)
    C=frozenset(range(m))
    dist=distances(F,frozenset(range(n)))
    reset=min((v for S,v in dist.items() if len(S)==1),default=None)
    if reset is None:
        return False
    assert reset<=n-m+1+2*H+(m-2)*(n+H)<=(n-1)**2
    assert min(v for S,v in distances(F,C).items() if len({P[i] for i in S})<m)<=n-m+1
    for mask in range(1,2**m-1):
        S=frozenset(i for i in C if mask>>i&1)
        start=frozenset(i for i in range(n) if P[i] in S)
        q=deque([(start,0)])
        seen={start}
        while q:
            T,d=q.popleft()
            if len(C&T)>len(S):
                assert d<=n
                break
            for f in F:
                U=frozenset(i for i in range(n) if f[i] in T)
                if U not in seen:
                    seen.add(U)
                    q.append((U,d+1))
        else:
            raise AssertionError('no expansion')
    return True

def family(s,p):
    m=s*p
    rows=[range(i*p,(i+1)*p) for i in range(s)]
    a=[i*p+(j+1)%p for i in range(s) for j in range(p)]+[i*p for i in range(s)]
    b=[m+i for i in range(s) for j in range(p)]+list(range(m,m+s))
    F=[a,b]+[[i*p for i in range(s) for j in range(p)]+[u*p]*s for u in range(s)]
    assert average_test(F,m,a,rows)
    for f in F:
        for row in rows:
            assert all(a[f[i]] in row for i in row)
    assert verify(F,m,a,1)

def sample():
    # Three pairs and three transient points. Random type transitions.
    # Across the three rows each type chooses a permutation or the
    # three constant destinations in random order over three letters.
    rng=Random(920)
    a=[1,0,3,2,5,4,0,2,4]
    rows=[[0,1],[2,3],[4,5]]
    index=lambda i,t:2*i+t if t<2 else 6+i
    good=0
    for _ in range(250):
        F=[[0]*9 for j in range(3)]
        for t in range(3):
            destinations=([rng.sample(range(3),3) for _ in F] if rng.randrange(2)
                          else [[j]*3 for j in rng.sample(range(3),3)])
            common=rng.randrange(3)
            for f,D in zip(F,destinations):
                u=common if len(set(D))==1 else rng.randrange(3)
                for i in range(3):
                    f[index(i,t)]=index(D[i],u)
        F.append(a)
        assert average_test(F,6,a,rows)
        good+=verify(F,6,a,1)
    print('synchronizing samples',good)

if __name__=='__main__':
    for s,p in [(3,2),(3,3),(4,2),(5,2)]:
        family(s,p)
    sample()
    for n in range(2,120):
        for m in range(2,n+1):
            h=n-m
            assert h+1+2*h+(m-2)*(n+h)<=(n-1)**2

