"""Run from the repository root with Python 3 and assertions enabled."""
from itertools import combinations,product,islice
from pathlib import Path
import runpy,random
lib=runpy.run_path(str(Path(__file__).with_name("check-opposite-orders.py")))
rank=lib["rank"]

def test(I):
    # Only prefix pairs can participate. Check all common centers.
    pairs=[i for i,(S,B) in enumerate(I,1) if len(S)==2]
    if not pairs:return []
    k=pairs[0]
    b=max((i for i,(S,B) in enumerate(I,1) if len(B)==1),default=0)
    failures=[]
    for i,h,j in combinations(pairs,3):
        U,A=I[i-1]
        V,B=I[h-1]
        W,C=I[j-1]
        if not set(U)&set(V)&set(W):continue
        if rank(A+B+C)>=3:continue
        assert i==k and len(A)==len(B)==1
        assert len(C)<=2
        if len(C)==2:
            assert set(C)=={A[0],B[0]} and j>=b+k
        else:assert A[0]^B[0]==C[0]
        failures.append((i,h,j,len(C)+1))
    return failures

def sample():
    rng=random.Random(732)
    for n in (3,4,5,6,7,8,9,10):
        seq=(combinations(product(range(n),repeat=n),2) if n<5
             else lib["m"]["lib"]["old"]["lib"]["samples"](n,random.Random(732) if n==5 else rng))
        total=pair=two=three=0
        for fs in seq:
            for w in islice(lib["shortest"](n,fs),None if n<5 else 2):
                I=lib["data"](n,fs,w)
                found=uniform(n,fs,w,I)
                total+=1
                pair+=sum(len(S)==2 for S,B in I)>=3

                two+=any(t==2 for i,h,j,t in found)
                three+=any(t==3 for i,h,j,t in found)
        print(n,total,pair,two,three,flush=True)

def example():
    fs=((0,1,1,0),(0,2,1,0),(0,1,3,0),(0,1,2,0))
    words=list(lib["shortest"](4,fs))
    assert len(words)==8 and all(len(w)==4 for w in words)
    w=(0,1,2,3)
    assert w in words
    I=lib["data"](4,fs,w)
    assert uniform(4,fs,w,I)==[(1,2,3,3)]
    assert I==[([0,1],[4]),([0,2],[2]),([0,3],[2,4])]
    v=w[2:3]+w[1:]
    assert v in words
    J=lib["data"](4,fs,v)
    assert len(J[0][0])==3 and not test(J)
    print("exchange",w,v,I,J,flush=True)

def uniform(n,fs,w,I):
    failures=test(I)
    for i,h,j,t in failures:
        if t!=3:continue
        b=max(q for q,(S,B) in enumerate(I,1) if len(B)==1)
        if j==b+i:
            v=w[b:j]+w[i:]
            P,T=lib["m"]["old"]["cuts"](n,fs,v)
            assert len(v)==len(w) and len(set(P[i]))>=3
            assert len(set(P[-1]))==1
    return failures

if __name__=="__main__":
    example()
    sample()
