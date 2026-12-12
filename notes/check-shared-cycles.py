"""Binary space elimination, using only Python 3. Run without -O."""
from functools import lru_cache
from itertools import combinations, product, permutations
from pathlib import Path
import runpy

old=runpy.run_path(str(Path(__file__).with_name("check-shortest-cuts.py")))
cuts,shortest=old["cuts"],old["shortest"]
zero=frozenset([0])

def span(vectors):
    s=zero
    for v in vectors:
        if v not in s:
            s=s.union(u^v for u in s)
    return s

def dim(s):
    assert len(s) & (len(s)-1)==0
    return len(s).bit_length()-1

def rank(rows):
    basis={}
    for v in rows:
        while v:
            k=v.bit_length()
            if k not in basis:
                basis[k]=v
                break
            v ^= basis[k]
    return len(basis)

def eliminate(W,order):
    W=W.copy()
    ans=0
    for i,x in enumerate(order):
        star={y:W.get(tuple(sorted((x,y))),zero) for y in order[i+1:]}
        star={y:s for y,s in star.items() if s!=zero}
        ans+=dim(span(v for s in star.values() for v in s))
        for a,b in combinations(sorted(star),2):
            common=star[a]&star[b]
            if len(common)>1:
                W[a,b]=span(W.get((a,b),zero)|common)
    return ans

def direct(n,W):
    return rank((v<<(x*n))^(v<<(y*n)) for (x,y),space in W.items() for v in space)

def family(t):
    n=10*t
    fs=(tuple(range(1,n))+(0,),tuple(range(n-1))+(0,))
    w=(1,)+((0,)*(n-1)+(1,))*(n-2)
    P,T=cuts(n,fs,w)
    at={frozenset(P[i]):i for i in range(1,len(w))}
    assert len(at)==n*(n-2)
    used=set()
    for j in range(t):
        base=6*j
        a,b,c,d=range(base+2,base+6)
        edges=[(a,b),(a,c),(b,c),(b,d),(c,d)]
        for k in range(t):
            for h,(x,y) in enumerate(edges):
                s=base+h
                i=at[frozenset(range(s,6*t+k+1))]
                assert x in P[i] and y in P[i] and i not in used
                used.add(i)
                for z in (7*t+k,8*t+k,9*t+k):
                    assert T[i].count(T[i][z])==1 and z not in P[i]
    assert len(used)==5*t*t
    # All components are isomorphic. Work in three blocks of t columns.
    X=span(1<<i for i in range(t))
    Y=span(1<<(t+i) for i in range(t))
    Z=span(1<<(2*t+i) for i in range(t))
    D=span((1<<i)|(1<<(t+i)) for i in range(t))
    for direct_space,r in [(D,4*t),(Z,5*t)]:
        assert all(len(A&B)==1 for A,B in combinations([X,Y,direct_space],2))
        W={(0,1):X,(0,2):X,(1,2):direct_space,(1,3):Y,(2,3):Y}
        assert eliminate(W,[0,3,1,2])==direct(max(4,3*t),W)==r
    print("family",n,"cuts",len(used),"loss",t*t,"repaired loss",0)

@lru_cache(None)
def check(n,key):
    W=dict(key)
    lower=eliminate(W,list(range(n)))
    exact=direct(n,W)
    assert lower<=exact
    best=max(eliminate(W,p) for p in permutations(range(n))) if lower<exact else lower
    assert best<=exact
    return lower,exact,best

def small(n):
    count=tests=gap=miss=rem=fail=0
    for fs in combinations(product(range(n),repeat=n),2):
        for w in shortest(n,fs):
            count+=1
            P,T=cuts(n,fs,w)
            layers=[{}]
            for i in range(1,len(w)):
                S=sorted(set(P[i]))
                f=T[i]
                space=span(sum(1<<x for x in range(n) if f[x]==a)
                           for a in set(f)-{f[S[0]]})
                for W in layers[:]:
                    N=W.copy()
                    for e in combinations(S,2):
                        N[e]=span(N.get(e,zero)|space)
                    layers.append(N)
            for mask,W in enumerate(layers):
                if not mask:continue
                tests+=1
                low,r,best=check(n,tuple(sorted(W.items())))
                gap+=int(low<r)
                miss+=int(low<mask.bit_count())
                rem+=int(best<r)
                fail+=int(best<mask.bit_count())
                assert r>=mask.bit_count()
    print(n,count,"words",tests,"subsets",gap,"strict bounds",miss,"misses",rem,"best strict",fail,"best misses",flush=True)

if __name__=="__main__":
    for t in range(1,7):family(t)
    for n in range(2,5):small(n)
def sample(n):
    import random
    rng=random.Random(73)
    words=tests=strict=0
    for fs in old["samples"](n,rng):
        w=next(shortest(n,fs),None)
        if not w:continue
        words+=1
        P,T=cuts(n,fs,w)
        for _ in range(5):
            I=[i for i in range(1,len(w)) if rng.random()<0.5]
            if not I:continue
            tests+=1
            W={}
            for i in I:
                S=sorted(set(P[i]))
                f=T[i]
                space=span(sum(1<<x for x in range(n) if f[x]==a)
                           for a in set(f)-{f[S[0]]})
                for e in combinations(S,2):
                    W[e]=span(W.get(e,zero)|space)
            r=direct(n,W)
            assert r>=len(I)
            low=eliminate(W,list(range(n)))
            assert low<=r
            if low<r:
                strict+=1
                assert any(eliminate(W,p)==r for p in permutations(range(n)))
    print(n,words,"sample words",tests,"nonempty draws",strict,"strict",flush=True)

if __name__=="__main__":
    import sys
    if "--sample" in sys.argv:
        for n in range(5,9):sample(n)
