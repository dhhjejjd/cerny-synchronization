"""Run with Python 3, assertions enabled."""
from fractions import Fraction
from itertools import combinations, islice
from pathlib import Path
import random, runpy
prev=runpy.run_path(str(Path(__file__).with_name("check-chronological-pairs.py")))
lib,excess=prev["lib"],prev["excess"]

def prune(n,D):
    E=set(D)
    while True:
        adj=[set() for _ in range(n)]
        for x,y in E:
            adj[x].add(y)
            adj[y].add(x)
        drop=set()
        for x,y in E:
            if min(len(adj[x]),len(adj[y]))<2:
                drop.add((x,y))
                continue
            den=Fraction(len(D[x,y])-2,n-2).denominator
            limit=3 if den & (den-1)==0 else 4
            for a,b in ((x,y),(y,x)):
                seen={a}
                todo=[a]
                for u in todo:
                    for v in adj[u]-seen:
                        if (u,v)==(a,b):continue
                        seen.add(v)
                        todo.append(v)
                if b in seen:break
                if all(len(adj[u])<=limit for u in seen):
                    drop.add((x,y))
                    break
        if not drop:return E
        E-=drop

def check(n,D):
    old=not excess(n,D)[0]
    new=not excess(n,prune(n,D))[0]
    assert not old or new
    assert lib["scalar_nullity"](n,lib["complete"](n,D))==0
    return old,new

def dumbbells():
    edges=[(0,1),(0,2),(1,2),(2,3),(3,4),(3,5),(4,5)]
    count=0
    # All orders, one deterministic legal third point per edge if possible.
    from itertools import permutations
    for order in permutations(edges):
        D={}
        for e in order:
            B=next((set(e)|{z} for z in range(6) if z not in e
                    and all(not set(f)<=set(e)|{z} for f in D)),None)
            if B is None:break
            D[e]=B
        else:
            assert check(6,D)==(False,True)
            rows=lib["rows"](6,lib["complete"](6,D))
            assert lib["rank"](rows)==15
            count+=1
    print("two triangles with a bridge",count,flush=True)

def sample():
    rng=random.Random(732)
    for n in range(6,11):
        total=old=new=0
        for fs in lib["old"]["lib"]["samples"](n,rng):
            d=None
            for w in islice(lib["shortest"](n,fs),2):
                if d is None:d=lib["distances"](n,fs)
                P,T=lib["cuts"](n,fs,w)
                D={}
                for i in range(1,len(w)):
                    S=sorted(set(P[i]))
                    e=next((e for e in combinations(S,2) if d[e]==len(w)-i),None)
                    if e is None:continue
                    B={x for x in range(n) if T[i][x]==T[i][e[0]]}
                    if len(B)>2:
                        assert e not in D and all(not set(f)<=B for f in D)
                        D[e]=B
                a,b=check(n,D)
                total+=1
                old+=a
                new+=b
        print(n,total,old,new,flush=True)

if __name__=="__main__":
    dumbbells()
    sample()
