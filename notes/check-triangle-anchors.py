"""Binary row checks for triangle-anchors.md. Run without -O."""
from pathlib import Path
from itertools import combinations, islice, permutations
import random,runpy
lib=runpy.run_path(str(Path(__file__).with_name("check-opposite-orders.py")))
old=lib["m"]["old"]
certificate=lib["certificate"]

def local(I,x):
    return lib["m"]["match"]([B for S,B in I if x in S])

def triangle(edges,T):
    for j,(u,v) in edges:
        t=T[j]
        for x in (u,v):
            labels={t[a+b-x] for i,(a,b) in edges if i<j and x in (a,b)}
            if any(t[a] in labels and t[b] in labels
                   for i,(a,b) in edges if i<j):return True
    return False

def paired(n,fs,w,d,follow=False):
    P,T=old["cuts"](n,fs,w)
    edges=[]
    I=[]
    last=None
    for i,(S,B) in enumerate(lib["data"](n,fs,w),1):
        if follow and last:
            e=tuple(sorted(fs[w[i-1]][x] for x in last))
            assert set(e)<=set(S) and d[e]==len(w)-i
        else:e=next((p for p in combinations(S,2) if d[p]==len(w)-i),None)
        if e is None:continue
        assert all(T[i][u]!=T[i][v] for j,(u,v) in edges)
        edges.append((i,e))
        I.append((e,B))
        last=e
    return I,triangle(edges,T)

def peel(n,I):
    L=list(range(n))
    p=[]
    while L:
        x=next((x for x in L if local(I,x)),None)
        if x is None:return None
        p.insert(0,x)
        L.remove(x)
        I=[(S,B) for S,B in I if x not in S]
    return p

def sample():
    rng=random.Random(732)
    for n in range(6,11):
        count=clear=single=bad=stuck=0
        for fs in lib["m"]["lib"]["old"]["lib"]["samples"](n,rng):
            d=None
            for w in islice(lib["shortest"](n,fs),2):
                if d is None:d=old["distances"](n,fs)
                I,tri=paired(n,fs,w,d)
                count+=1
                clear+=not tri
                k=sum(not local(I,x) for x in range(n))
                assert tri or k<=1
                single+=k<=1
                p=tuple(range(n))
                if not certificate(n,I,p) and not certificate(n,I,p[::-1]):
                    bad+=1
                    assert k>=2
                q=peel(n,I)
                if q is None:stuck+=1
                else:assert certificate(n,I,q)
        print(n,count,clear,single,bad,stuck,flush=True)

def shortest_example():
    fs=([2,3,4,1,0,5],[5,1,4,1,2,1])
    words=list(lib["shortest"](6,fs))
    w=(1,0,0,1,0,1,1)
    assert len(words)==3 and w in words
    full=lib["data"](6,fs,w)
    assert [S for S,B in full]==[[1,2,4,5],[0,3,4,5],[0,1,2,5],[1,4,5],[0,3,5],[1,5]]
    d=old["distances"](6,fs)
    I,tri=paired(6,fs,w,d,True)
    assert tri
    assert [S for S,B in I]==[(2,4),(0,4),(0,2),(4,5),(0,5),(1,5)]
    assert [set(B) for S,B in I]==[{1},{4},{16},{1,4},{4,16},{1,4,16}]
    p=(0,1,2,3,5,4)
    bad={p for p in permutations(range(6)) if not certificate(6,I,p)}
    assert len(bad)==360 and p in bad and p[::-1] in bad
    assert sum(p[::-1] in bad for p in bad)==120
    assert all(certificate(6,full,p) for p in permutations(range(6)))
    print("coherent",len(bad),"both",120,"full",0,flush=True)
def example():
    fs=[(0,0,0,0,0,0,1,0),(0,2,5,4,1,0,7,5),(4,6,5,2,2,0,1,7),
        (1,0,0,0,6,4,1,0),(0,1,5,0,0,5,3,0),(7,0,1,4,2,6,4,2),
        (1,2,2,0,0,2,1,0)]
    w=tuple(range(7))
    P,T=old["cuts"](8,fs,w)
    for i,j in combinations(range(8),2):
        assert len({T[j][x] for x in P[i]})>1
    I=lib["data"](8,fs,w)
    assert len(next(lib["shortest"](8,fs)))==2
    for i,j,k in [(0,1,4),(2,3,5)]:
        a,b=I[i][1],I[j][1]
        assert len(a)==len(b)==1 and not a[0]&b[0] and set(I[k][1])==set(a+b)
    assert [S for S,B in I]==[[0,1],[0,2],[4,5],[4,6],[0,3],[4,7]]
    assert triangle([(i,S) for i,(S,B) in enumerate(I,1)],T)
    p=(4,1,2,3,5,6,7,0)
    assert not certificate(8,I,p) and not certificate(8,I,p[::-1])
    assert certificate(8,I,tuple(range(8)))
    both=sum((p.index(0)==max(map(p.index,range(4))) and
              p.index(4)==min(map(p.index,range(4,8)))) or
             (p.index(0)==min(map(p.index,range(4))) and
              p.index(4)==max(map(p.index,range(4,8)))) for p in permutations(range(8)))
    assert both==5040

if __name__=="__main__":
    shortest_example()
    example()
    sample()
