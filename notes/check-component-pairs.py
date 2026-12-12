"""Component tests for chronological completion. Run without -O."""
from itertools import combinations, islice
from pathlib import Path
import random, runpy
prev=runpy.run_path(str(Path(__file__).with_name("check-bridge-pairs.py")))
lib,excess,prune=map(prev.get,("lib","excess","prune"))

def parts(E):
    left={v for e in E for v in e}
    while left:
        C={min(left)}
        while True:
            more={v for e in E if C.intersection(e) for v in e}
            if more==C:break
            C=more
        left-=C
        yield C

def cover2(E,C):
    return any(all(x in e or y in e for e in E) for x,y in combinations(C,2))

def reduce_graph(n,D,local=False):
    F=nonzero(n,D) if local else D.copy()
    while True:
        E=prune(n,F)
        drop=set()
        for C in parts(E):
            B={e for e in E if e[0] in C}
            if len(B)<=len(C) or cover2(B,C):
                drop.update(B)
                continue
            for x in C:
                star={e for e in B if x in e}
                neighbors={sum(e)-x for e in star}
                outside={z for z in C-{x} if tuple(sorted((x,z))) not in D}
                def count(z):
                    return sum(z in D[e] for e in star)
                if any(count(z)>=3 for z in neighbors):continue
                capacity=sum(max(0,count(z)-1) for z in outside)
                if capacity<1:
                    drop.update(star)
                elif capacity==1:
                    for e in star:
                        if not any(z in D[e] and count(z)>=2 for z in outside):
                            drop.add(e)
        if not drop:return E
        F={e:D[e] for e in E-drop}

def limit():
    D={}
    for i in range(5):
        for level,step in enumerate((1,2)):
            j=(i+step)%5
            e=tuple(sorted((i+5*level,j+5*level)))
            D[e]={i,j,i+5,j+5}
    for i in range(5):
        D[i,i+5]={i,i+5,10}
    seen=[]
    for e,B in D.items():
        assert set(e)<=B and all(not set(f)<=B for f in seen)
        seen.append(e)
    assert reduce_graph(11,D,local=True)==set(D)
    rows=lib["rows"](11,lib["complete"](11,D))
    assert lib["rank"](rows)==55
    print("Petersen example: 15 surviving edges, rank 55",flush=True)

def nonzero(n,D):
    sums=[[0]*n for _ in range(n)]
    F={}
    for (x,y),B in D.items():
        a,b=1-sums[x][y],1-sums[y][x]
        for z in B:
            sums[x][z]+=a
            sums[y][z]+=b
        if a and b:F[x,y]=B
    return F

def sample():
    rng=random.Random(732)
    for n in range(6,13):
        total=old=cover=new=0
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
                E=prune(n,D)
                a=not excess(n,E)[0]
                b=all(len(F:={e for e in E if e[0] in C})<=len(C)
                      or cover2(F,C) for C in parts(E))
                c=not reduce_graph(n,D)
                if not c:
                    assert not reduce_graph(n,D,local=True)
                    print("residual",n,fs,w,D,sorted(reduce_graph(n,D)),flush=True)
                assert a<=b<=c
                assert lib["scalar_nullity"](n,lib["complete"](n,D))==0
                total+=1
                old+=a
                cover+=b
                new+=c
        print(n,total,old,cover,new,flush=True)

if __name__=="__main__":
    limit()
    sample()
