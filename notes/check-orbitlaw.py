"""Exact small-instance tests for return distributions. Python 3.10+."""
from itertools import product
from math import gcd,lcm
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
def verify(lengths,fs,H):
    g=gcd(*lengths)
    n=sum(lengths)
    a=shifts(lengths)
    d=lcm(*lengths)-1
    K=sum(sum(l%t==0 for t in range(2,l+1)) for l in lengths)
    mu=[]
    for f in fs:
        off=0
        for j,l in enumerate(lengths):
            counts=[f[off:off+l].count(x) for x in range(n)]
            assert all((g*t)%l==0 for t in counts)
            v=tuple(g*t//l for t in counts)
            if j==0:
                mu.append(v)
            assert v==mu[-1]
            off+=l
    if not sync(a,fs):
        return None
    # Push integral masses, recording a witness (source, word).
    reach={v:(i,()) for i,v in enumerate(mu)}
    best={}
    targets=[]
    for i,v in enumerate(mu):
        R=[j for j,x in enumerate(v) if x]
        for flags in product((0,1),repeat=len(R)):
            T=frozenset(j for j,t in zip(R,flags) if t)
            if 0<len(T)<len(R):
                targets.append((i,T))
    for depth in range(1,K+1):
        todo={}
        for v,(src,w) in reach.items():
            for t in range(d+1):
                for i,f in enumerate(fs):
                    y=act(v,f)
                    todo.setdefault(y,(src,w+((t,i),)))
                    for z,T in targets:
                        if i==z and (z,T) not in best:
                            if sum(y[x] for x in T)>sum(mu[z][x] for x in T):
                                best[z,T]=(src,w+((t,i),))
                v=act(v,a)
        reach=todo
        if len(best)==len(targets):
            break
    assert len(best)==len(targets)
    M,i,target=max((x,i,j) for i,v in enumerate(mu) for j,x in enumerate(v))
    S={target}
    suffix=()
    while sum(mu[i][x] for x in S)<g:
        T=frozenset(x for x in S if mu[i][x])
        src,word=best[i,T]
        old=sum(mu[i][x] for x in S)
        for t,j in reversed(word):
            S={x for x,y in enumerate(fs[j]) if y in S}
            for _ in range(t):
                S={x for x,y in enumerate(a) if y in S}
        assert sum(mu[src][x] for x in S)>old
        i=src
        suffix=word+suffix
    # Lift the maps to letters with a chain of height H.
    A=a+[0 if j==0 else n+j-1 for j in range(H)]
    B=[]
    for f in fs:
        b=list(f)
        for _ in range(H):
            b=[a.index(x) for x in b]
        if H and 0 in f:
            b[f.index(0)]=n+H-1
        B.append(b+[0]*H)
    explicit=[A]*H
    for t,j in ((0,i),)+suffix:
        explicit.extend([A]*t+[B[j]]+[A]*H)
    Q=set(range(n+H))
    for letter in explicit:
        Q={letter[x] for x in Q}
    assert Q=={target}
    assert len(explicit)<=H+H+1+(g-M)*K*(d+H+1)
    return max((len(w) for _,w in best.values()),default=0)


if __name__=='__main__':
    assert verify([3,3],[(0,1,3,0,3,1)],0)==2
    rng=Random(23)
    for lengths in ([3,3],[5,5],[3,3,3],[3,6],[5,10],[4,4]):
        g=gcd(*lengths)
        total=0
        for j in range(100):
            fs=[]
            for _ in range(1+j%2):
                R=rng.sample(range(sum(lengths)),g)
                if j%3==0:
                    R[0]=R[1]
                fs.append(sum((rng.sample(R*(l//g),l) for l in lengths),[]))
            if verify(lengths,fs,j%4) is not None:
                total+=1
        print(lengths,total)
