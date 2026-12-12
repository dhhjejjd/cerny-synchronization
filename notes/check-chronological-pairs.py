"""Finite checks of chronological pair completion, Python 3 without -O."""
import random,runpy
from pathlib import Path
from itertools import combinations,islice,product
lib=runpy.run_path(str(Path(__file__).with_name("check-ordered-completion.py")))
complete,nullity=lib["complete"],lib["scalar_nullity"]

def excess(n,edges):
    groups=[{x} for x in range(n)]
    for x,y in edges:
        u,v=groups[x],groups[y]
        if u!=v:
            for z in u|v:groups[z]=u|v
    parts={frozenset(g) for g in groups}
    surplus=[sum(x in U for x,y in edges)-len(U) for U in parts]
    return sum(max(0,s) for s in surplus),any(s>=0 for s in surplus)

def order(n,D):
    left=dict(D)
    answer={}
    while left:
        # Place last a pair whose set contains no other remaining pair.
        e=next((e for e,A in left.items()
                if all(f==e or not set(f)<=A for f in left)),None)
        if e is None:return None
        answer[e]=left.pop(e)
    return dict(reversed(list(answer.items())))

def cycles(n):
    E=[(0,1),(1,2),(2,3),(0,3)]
    options=[[set(e)|set(C) for k in range(1,n-2)
              for C in combinations(sorted(set(range(n))-set(e)),k)] for e in E]
    count=0
    for sets in product(*options):
        D=order(n,dict(zip(E,sets)))
        if D is not None:
            count+=1
            assert nullity(n,complete(n,D))==0
    print(n,"ordered assignments on a fixed four-cycle",count,flush=True)

def test(n,fs,w,d):
    P,T=lib["cuts"](n,fs,w)
    D={}
    for i in range(1,len(w)):
        S=sorted(set(P[i]))
        p=next((e for e in combinations(S,2) if d[e]==len(w)-i),None)
        if p is None:continue
        t=T[i]
        B={x for x in range(n) if t[x]==t[p[0]]}
        if len(B)>2:
            assert p not in D and all(not set(e)<=B for e in D)
            D[p]=B
    loss,_=excess(n,D)
    tau=next(k for k in range(loss+1) if any(
        not excess(n,[e for e in D if set(e).isdisjoint(Z)])[0]
        for Z in combinations(range(n),k)))
    assert nullity(n,complete(n,D))==0
    colors={}
    for x in range(n):
        if x in colors:continue
        colors[x]=0
        todo=[x]
        for u in todo:
            for e in D:
                if u not in e:continue
                v=sum(e)-u
                if v not in colors:
                    colors[v]=1-colors[u]
                    todo.append(v)
    # A component of a pseudoforest has an even cycle precisely when
    # it has a cycle but no same-color edge in its BFS coloring.
    cross=[(x,y) for x,y in D if colors[x]!=colors[y]]
    even=not loss and excess(n,cross)[1]
    return not loss,even,loss,tau

if __name__=="__main__":
    for n in (5,6):cycles(n)
    rng=random.Random(732)
    for n in (3,4,6,7,8,9,10):
        seq=combinations(product(range(n),repeat=n),2) if n<=4 else lib["old"]["lib"]["samples"](n,rng)
        total=covered=even=largest=max_tau=0
        for fs in seq:
            d=None
            for w in islice(lib["shortest"](n,fs),None if n<=4 else 2):
                if d is None:d=lib["distances"](n,fs)
                c,e,l,tau=test(n,fs,w,d)
                total+=1
                covered+=c
                even+=e
                largest=max(largest,l)
                max_tau=max(max_tau,tau)
        print(n,total,covered,even,largest,max_tau,flush=True)
