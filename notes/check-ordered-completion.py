"""Python 3 checks for ordered-completion.md. Do not use -O."""
from itertools import combinations, product, islice
from pathlib import Path
import random, runpy
old=runpy.run_path(str(Path(__file__).with_name("check-tight-pairs.py")))
distances,cuts,shortest=(old[k] for k in ("distances","cuts","shortest"))
rank=old["lib"]["rank"]

def rows(n,D):
    return [[(int(a==x)-int(a==y))*int(b not in B)
             for a in range(n) for b in range(n)]
            for (x,y),B in D.items()]

def scalar_nullity(n,D):
    # Exceptional edges first in time order, defaults last.
    w=[[0]*n for _ in range(n)]
    for x in range(n):
        used=set()
        sums=[0]*n
        for (i,j),B in D.items():
            if x not in (i,j):continue
            y=i+j-x
            assert x in B and y in B and not used.intersection(B)
            used.add(y)
            w[x][y]=1-sums[y]
            for z in B:sums[z]+=w[x][y]
    eq=[]
    for x in range(n):
        a=[0]*n
        a[x]=sum(w[x])-1
        if a[x]:eq.append(a)
    for x,y in D:
        a=[0]*n
        a[x],a[y]=w[x][y],w[y][x]
        eq.append(a)
    return n-rank(eq)

def complete(n,partial):
    D=partial.copy()
    for e in combinations(range(n),2):D.setdefault(e,set(e))
    return D

def example():
    n=7
    D={}
    coeff={}
    for i in range(6):
        e=tuple(sorted((i,(i+1)%6)))
        D[e]={i,(i+1)%6,(i+3)%6,(i+4)%6}
        if i%2==0:D[e].add(6)
        coeff[e]=(-1)**i*(1 if e[0]==i else -1)
    for i in range(3):
        coeff[i,i+3]=-(-1)**i
    D=complete(n,D)
    A=rows(n,D)
    assert len({tuple(sorted(B)) for B in D.values()})==len(D)
    assert all(sum(coeff.get(e,0)*v for e,v in zip(D,col))==0 for col in zip(*A))
    assert scalar_nullity(n,D)==len(A)-rank(A)==1
    print("seven-state example: rank 20 of 21")

def test(n,fs,w,d):
    P,T=cuts(n,fs,w)
    forced={}
    tight={}
    for i in range(1,len(w)):
        S=sorted(set(P[i]))
        t=T[i]
        B={x for x in range(n) if t[x]==t[S[0]]}
        if len(S)==len(set(t))==2:
            e=tuple(S)
            assert all(t[x]!=t[y] for x,y in forced)
            forced[e]=B
        p=next((e for e in combinations(S,2) if d[e]==len(w)-i),None)
        if p is not None:
            assert all(t[x]!=t[y] for x,y in tight)
            tight[p]=B
    assert forced.items()<=tight.items()
    for D in [complete(n,forced),complete(n,tight)]:
        assert scalar_nullity(n,D)==0
        if n<=4:assert rank(rows(n,D))==len(D)
    return len(forced),len(tight)

if __name__=="__main__":
    example()
    rng=random.Random(732)
    for n in (3,4,6,7,8,9,10):
        seq=combinations(product(range(n),repeat=n),2) if n<=4 else old["lib"]["samples"](n,rng)
        words=forced=tight=0
        for fs in seq:
            d=None
            for w in islice(shortest(n,fs),None if n<=4 else 2):
                if d is None:d=distances(n,fs)
                f,t=test(n,fs,w,d)
                words+=1
                forced+=f
                tight+=t
        print(n,words,forced,tight,flush=True)
