"""Python 3.10+. Independent subset BFS and partition tests."""
from itertools import combinations, product
from collections import deque, Counter
from math import isqrt

def reserve(n,b):
    return sum(n-min(2**u,(u+1)**2) for u in range(2,min(b,isqrt(n)-1)+1,2))

def partitions(n):
    if n==0:
        yield ()
        return
    z=1<<(n-1)
    for P in partitions(n-1):
        yield P+(z,)
        for i,B in enumerate(P):
            yield P[:i]+(z|B,)+P[i+1:]

def unions(P):
    U={0}
    for B in P:
        U |= {s|B for s in U}
    return U

def check(A,parts):
    n=len(A[0])
    F=(1<<n)-1
    rev=[[] for _ in range(F+1)]
    inv=[]
    for a in A:
        row=[sum(1<<i for i,y in enumerate(a) if S>>y&1) for S in range(F+1)]
        inv.append(row)
        for S,T in enumerate(row):
            rev[T].append(S)
    def bfs(seeds):
        D=dict.fromkeys(seeds,0)
        Q=deque(D)
        while Q:
            T=Q.popleft()
            for S in rev[T]:
                if S not in D:
                    D[S]=D[T]+1
                    Q.append(S)
        return D
    R=bfs([F])
    if len(R)!=F:
        return Counter()
    rt=min(R[1<<i] for i in range(n))
    E={}
    for k in range(1,n):
        D=bfs(S for S in R if S.bit_count()>k)
        E.update({S:D[S] for S in R if S.bit_count()==k})
    out=Counter(pairs=1)
    for P,U in parts:
        if not all(row[B].bit_count()==B.bit_count() for B in P for row in inv):
            continue
        b=len(P)
        d=max(E[S] for S in E if S not in U)
        out['certificates']+=1
        if min(map(lambda a:len(set(a)),A))<n-1:
            out['higher_defect']+=1
        charge=0
        i=0
        while len(P)>1:
            u=len(P)
            charge+=len({S.bit_count() for S in U if 2<=S.bit_count()<n})
            V={S for S in U if all(row[S] in U for row in inv)}
            assert V<U
            assert all(E[S]<=d+i+1 for S in U-V)
            T=tuple(S for S in V if S and not any(B and B!=S and B&S==B for B in V))
            assert unions(T)==V
            if len(T)==u-1:
                out['slow']+=1
                a,c=sorted(B.bit_count() for B in set(P)-set(T))
                assert all(B.bit_count() in (a,c,a+c) for B in P)
                assert len({S.bit_count() for S in U})<=(u+1)**2
            P,U=T,V
            i+=1
        upper=1+(n-2)*(d+b-1)-reserve(n,b)
        assert rt<=1+(n-2)*d+charge<=upper
    return out

def family(m):
    n=36*m*m
    # f has the cycle 0,2m,...,n-1 and sends m to zero.
    f=list(range(n))
    f[0],f[m]=2*m,0
    for i in range(2*m,n):
        f[i]=(i+1)%n
    g=[(i+1)%(2*m) if i<2*m else i for i in range(n)]
    assert Counter(f)==Counter(range(n))+Counter({0:1})-Counter({m:1})
    x,y=0,m
    for _ in range(m):
        x,y=g[x],g[y]
    assert (x,y)==(m,0)
    assert (f[0],f[m])==(2*m,0)
    assert {g[i] for i in range(2*m)}==set(range(2*m))
    assert all(f[i]==(i+1)%n for i in range(2*m,n))
    old=sum(max(0,n-2**u) for u in range(2,n.bit_length()+1))
    need=(m-1)*(n-2)
    assert old<need<=reserve(n,n-1)
    if m==20:
        print('n, old saving, required, new saving:',n,old,need,reserve(n,n-1))

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    for n in (2,3,4):
        parts=[(P,unions(P)) for P in partitions(n) if len(P)<n]
        total=Counter()
        for A in combinations(product(range(n),repeat=n),2):
            total.update(check(A,parts))
        print(n,total)
    for m in range(20,51):
        family(m)
    print('family checks passed')
