from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations
from collections import Counter
from pathlib import Path
import runpy

lib=runpy.run_path(str(Path(__file__).with_name("check-shared-cycles.py")))
shortest,cuts=lib["shortest"],lib["cuts"]

@lru_cache(None)
def basis(rows):
    piv={}
    for v in rows:
        v=tuple(map(Fraction,v))
        for i in range(len(v)):
            a=v[i]
            if a:
                if i in piv:
                    v=tuple(x-a*y for x,y in zip(v,piv[i]))
                else:
                    v=tuple(x/a for x in v)
                    for j,u in piv.items():
                        if u[i]:
                            piv[j]=tuple(x-u[i]*y for x,y in zip(u,v))
                    piv[i]=v
                    break
    return tuple(piv[i] for i in sorted(piv))

@lru_cache(None)
def meet(A,B):
    if not A or not B:return ()
    n=len(A[0])
    rows=tuple(v+v for v in A)+tuple(v+(0,)*n for v in B)
    return tuple(v[n:] for v in basis(rows) if not any(v[:n]))

def spaces(n,P,T,I):
    W={}
    for i in I:
        S=sorted(set(P[i]))
        t=T[i]
        rows=tuple(tuple(int(y==a) for y in t) for a in sorted(set(t)-{t[S[0]]}))
        for e in combinations(S,2):W[e]=basis(W.get(e,())+rows)
    return W

def exact(n,W):
    return len(basis(tuple(tuple(z*(int(i==x)-int(i==y)) for i in range(n) for z in v)
                           for (x,y),s in W.items() for v in s)))

def step(W,x):
    star={a+b-x:s for (a,b),s in W.items() if x in (a,b)}
    gain=len(basis(sum(star.values(),())))
    V={e:s for e,s in W.items() if x not in e}
    for a,b in combinations(sorted(star),2):
        C=meet(star[a],star[b])
        if C:V[a,b]=basis(V.get((a,b),())+C)
    return gain,V

def eliminate(W,order):
    ans=0
    for x in order:
        d,W=step(W,x)
        ans+=d
    return ans

@lru_cache(None)
def gain(n,key,block):
    return len(basis(tuple(tuple(z*(int(i==x)-int(i==y)) for i in block for z in v)
                           for (x,y),s in key if x in block or y in block for v in s)))
def block_value(n,W,p,k):
    ans=0
    for j in range(0,n,k):
        sub=p[j:j+k]
        g=gain(n,tuple(sorted(W.items())),tuple(sorted(sub)))
        if len(sub)==2:
            x,y=sub
            C=W.get(tuple(sorted(sub)),())
            U,V=(basis(sum((s for e,s in W.items() if a in e and b not in e),()))
                 for a,b in [(x,y),(y,x)])
            assert g==len(U)+len(V)+len(C)-len(meet(meet(U,V),C))
        ans+=g
        for x in sub:W=step(W,x)[1]
    return ans
def binary(n,P,T,I):
    W={}
    for i in I:
        S=sorted(set(P[i]))
        t=T[i]
        s=lib["span"](sum(1<<x for x in range(n) if t[x]==a)
                      for a in set(t)-{t[S[0]]})
        for e in combinations(S,2):W[e]=lib["span"](W.get(e,lib["zero"])|s)
    return W

def close(W,n):
    W=W.copy()
    while True:
        before=sum(map(len,W.values()))
        for x in range(n):
            W.update(step(W,x)[1])
        if sum(map(len,W.values()))==before:return W

if __name__=="__main__":
    fs=((2,3,6,5,1,0,4),(6,3,5,2,0,3,1))
    n=7
    w=(1,)*4+(0,)*5+(1,)*4
    assert list(shortest(n,fs))==[w]
    P,T=cuts(n,fs,w)
    Q=range(n)
    count=0
    for k in range(1,len(w)):
        for I in combinations(range(1,len(w)),k):
            W=binary(n,P,T,I)
            count+=1
            assert lib["eliminate"](W,list(Q))>=k
    print("natural binary order passes",count,"subsets")
    for I,p in [((4,5,6,8,9,10),(0,1,2,3,4,5,6)),
                ((4,5,6,8,9,11),(0,1,2,6,3,4,5)),
                ((4,5,6,8,9,10,11,12),(0,3,2,6,1,4,5))]:
        W=spaces(n,P,T,I)
        B=binary(n,P,T,I)
        r=exact(n,W)
        rb=lib["direct"](n,B)
        assert r<=sum((len(set(P[i]))-1)*(len(set(T[i]))-1) for i in I)
        hist=Counter(eliminate(W,o) for o in permutations(Q))
        binary_hist=Counter(lib["eliminate"](B,o) for o in permutations(Q))
        print(I,"Q",r,hist,"GF2",rb,binary_hist,flush=True)
        assert max(hist)<=r and max(binary_hist)<=rb
        if I[-1]==10:
            assert rb==23 and max(binary_hist)==22
            continue
        assert max(hist)==r-1
        assert block_value(n,W,p,2)==r
        V=close(W,n)
        assert exact(n,V)==r
        assert max(eliminate(V,o) for o in permutations(Q))==r-1
        print("two-row order",p,"rank",r,flush=True)
