"""Python 3.10+. Independent subset BFS and partition tests."""
from itertools import combinations, product
from collections import deque, Counter
from math import isqrt

def old(n,b):
    return sum(n-min(2**u,(u+1)**2) for u in range(2,min(b,isqrt(n)-1)+1,2))

def loss(n,u,t):
    if t==1: return max(0,n-1-u-u*u//3)
    if t==2: return max(0,n-(u+1)**3)
    return 0

def credit6(n,v):
    N=n-2
    return min(6*loss(n,v,1),3*(N+loss(n,v+1,2)),4*N)

def reserve(n,b):
    return (sum(credit6(n,v) for v in range(2,b+1))+5)//6

def rank(rows):
    piv={}
    for row in rows:
        for i in range(len(row)):
            a=row[i]
            if not a: continue
            if i not in piv:
                piv[i]=row
                break
            base=piv[i]
            row=[base[i]*x-a*y for x,y in zip(row,base)]
    return len(piv)

def step(n,P,T,inv,U):
    u,t=len(P),len(P)-len(T)
    sizes=sorted({B.bit_count() for B in P})
    def counts(C):
        return [sum(B.bit_count()==s and B&C==B for B in P) for s in sizes]
    equations=[]
    for row in inv:
        for C in T:
            equations.append([x-y for x,y in zip(counts(row[C]),counts(C))])
    assert len(sizes)-rank(equations)<=t+1
    minus=Counter(B.bit_count() for B in P)-Counter(C.bit_count() for C in T)
    sums={0}
    for x in minus.elements():
        sums|={z+x for z in sums}
    assert set(sizes)<=sums
    assert len({S.bit_count() for S in U if 2<=S.bit_count()<n})<=n-2-loss(n,u,t)
    assert sum(credit6(n,v) for v in range(u-t+1,u+1))<=6*((t-1)*(n-2)+loss(n,u,t))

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
            step(n,P,T,inv,U)
            out['drop'+str(u-len(T))]+=1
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
    n=4*m*m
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
    need=(m-1)*(n-2)
    assert old(n,n-1)<need<=reserve(n,n-1)
    if m==20: print('previous, needed, new:',old(n,n-1),need,reserve(n,n-1))

def larger(t):
    # P contains pairs of sizes (1,j), j=1,...,t, and a spare t+1.
    # Exchange each literal pair with a singleton slot of equal total.
    n=0
    P=[]
    for j in range(1,t+1):
        P.extend([1<<n,((1<<j)-1)<<(n+1)])
        n+=1+j
    P.append(((1<<(t+1))-1)<<n)
    n+=t+1
    T=[P[2*j]|P[2*j+1] for j in range(t)]+[P[-1]]
    # Use one spare for each sum instead, allowing all exchanges.
    for j in range(2,t+1):
        P.append(((1<<j)-1)<<n)
        T.append(P[-1])
        n+=j
    # Inverse groupings: swap equal-size old blocks, or exchange
    # a literal merged pair with the spare of equal total.
    inv=[]
    def exchange(a,b):
        inv.append({C: ((C&~(a|b)) | (a if C&b else 0) |
                       (b if C&a else 0)) for C in T})
    for a,b in combinations(P,2):
        if a.bit_count()==b.bit_count(): exchange(a,b)
    for a in T[:t]:
        exchange(a,next(b for b in T[t:] if b.bit_count()==a.bit_count()))
    # Within-slot permutations have identity grouping.
    inv.append({C:C for C in T})
    step(n,P,T,inv,unions(P))

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    for n in (2,3,4):
        parts=[(P,unions(P)) for P in partitions(n) if len(P)<n]
        total=Counter()
        for A in combinations(product(range(n),repeat=n),2):
            total.update(check(A,parts))
        print(n,total)
    for t in range(1,7): larger(t)
    for n in range(3,81):
        for u in range(2,n):
            for t in range(1,u):
                assert sum(credit6(n,v) for v in range(u-t+1,u+1))<=6*((t-1)*(n-2)+loss(n,u,t))
    for m in range(20,51):
        family(m)
    print('family checks passed')

