"""Checks for two-dimensional-cuts.md. Python 3.10+, assertions enabled."""
from itertools import combinations,product
from pathlib import Path
import runpy

layers = runpy.run_path(str(Path(__file__).with_name("check-forest-layers.py")))
lib = layers["lib"]
rank = lib["rank"]


def check(n,F,w):
    P,T = lib["cuts"](n,F,w)
    masks = [[sum(1<<x for x in range(n) if t[x]==a)
              for a in sorted(set(t)-{t[0]})] for t in T]
    low = [i for i in range(1,len(w)) if rank(masks[i]+masks[i+1])==2]
    assert all(len(masks[i])==1 for i in low)
    binary = [m[0] for m in masks if len(m)==1]
    assert len(set(binary))==len(binary)
    groups = {}
    for i in low:
        W = {0}
        for v in masks[i]+masks[i+1]:
            W |= {u^v for u in W}
        groups.setdefault(tuple(sorted(W)),[]).append(i)
    triples = [g for g in groups.values() if len(g)>=3]
    assert len(triples)<=1
    for g in triples:
        k = g[-1]
        assert g==[k-2,k-1,k] and len(masks[k+1])==2
        assert not set.intersection(*(set(P[i]) for i in g))
    M = {i:[(f<<(n*x))^(f<<(n*y)) for f in masks[i]+masks[i+1]
            for x,y in combinations(set(P[i]),2)] for i in low}
    count = 0
    for m in range(1,len(low)+1):
        for I in combinations(low,m):
            t = layers["score"](n,[(sorted(set(P[i])),1) for i in I])
            R = rank(v for i in I for v in M[i])
            delta = R-2*t
            assert delta>=0
            bound = t+1 if delta==0 else t+delta*((1<<(delta+2))-2)
            assert m<=bound
            count += 1
    return count,int(bool(triples))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for n in (2,3,4):
        words = subsets = triples = 0
        for F in combinations(product(range(n),repeat=n),2):
            for w in lib["shortest"](n,F):
                c,h = check(n,F,w)
                words += 1
                subsets += c
                triples += h
        print(n,words,subsets,triples)
    for n in range(3,11):
        F = (tuple(range(1,n))+(0,),tuple(range(n-1))+(0,))
        w = (1,)+((0,)*(n-1)+(1,))*(n-2)
        check(n,F,w)
