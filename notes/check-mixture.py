"""Exact small-instance tests for averaged laws. Python 3.10+."""
from itertools import product
from math import lcm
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

def verify(lengths,fs,H,weights=None):
    n=sum(lengths)
    a=shifts(lengths)
    d=lcm(*lengths)-1
    K=sum(sum(l%t==0 for t in range(1,l+1)) for l in lengths)-1
    weights=weights or [1]*n
    total=sum(weights)
    mu=[act(weights,f) for f in fs]
    # Equal return probabilities and a cycle-constant starting law.
    off=0
    for l in lengths:
        assert sum(sum(y[off:off+l]) for y in mu)==sum(weights[off:off+l])*len(fs)
        off+=l
    if not sync(a,fs):
        return None
    M=max(map(max,mu))
    levels=set()
    for v in mu:
        vals={0}
        for x in v:
            vals|={y+x for y in vals}
        levels.update(x for x in vals if M<=x<total)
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
    while sum(mu[i][x] for x in S)<total:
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
    assert len(explicit)<=H+H+1+len(levels)*K*(d+H+1)
    return max((len(w) for _,w in best.values()),default=0)



if __name__=='__main__':
    rng=Random(74)
    count=0
    for s,p in [(2,3),(2,5),(3,3),(4,3),(2,7)]:
        n=s*p
        for j in range(60):
            # Allocate p output sites to each return, each used s times.
            sites=rng.sample(range(n),n)
            fs=[rng.sample(sites[i:i+p]*s,n) for i in range(0,n,p)]
            if verify([p]*s,fs,j%4) is not None:
                count+=1
    print('Synchronized random cases:',count)
    for p in [3,5,7,11]:
        f=[0,0]+list(range(p+2,2*p))+[p,p]+list(range(p+2,2*p))
        c=[(i+p)%(2*p) for i in f]
        assert any(f[:p].count(i)!=f[p:].count(i) for i in range(2*p))
        for H in [0,p]:
            h=verify([p,p],[f,c],H)
            assert h is not None
            print('p,H,largest block count:',p,H,h)

    count=0
    for p in (3,5):
        for _ in range(40):
            f=rng.choices(range(2*p),k=2*p)
            u=sum(x>=p for x in f[:p])
            v=sum(x<p for x in f[p:])
            if u*v and u!=v:
                if verify([p,p],[f],0,[v]*p+[u]*p) is not None:
                    count+=1
    print('Unequal stationary rows:',count)
