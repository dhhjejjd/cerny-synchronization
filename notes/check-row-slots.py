"""Binary row certificates. Run with Python 3 without -O."""
from itertools import islice, combinations, product
from pathlib import Path
import random,runpy
old=runpy.run_path(str(Path(__file__).with_name("check-row-reserve.py")))
lib=old["lib"]
rank=old["rank"]

def match(groups):
    try:
        lib["representatives"](groups)
    except AssertionError as exc:
        if str(exc)!="no augmentation":raise
        return False
    return True

def data(n,fs,w):
    P,T=old["cuts"](n,fs,w)
    items=[]
    for i in range(1,len(w)):
        S=sorted(set(P[i]))
        t=T[i]
        B=[sum(1<<z for z in range(n) if t[z]==a)
           for a in sorted(set(t)-{t[S[0]]})]
        items.append((S,B))
    return items

def test(n,items):
    rows=[[f<<(n*x) for f in B for x in S] for S,B in items]
    full=[[(f<<(n*x))^(f<<(n*S[0])) for f in B for x in S[1:]] for S,B in items]
    if match(rows*2):stage=1
    elif match([[1<<(n*n)]+g for g in rows]*2):stage=2
    else:
        copies=[]
        for g,(S,B) in zip(rows,items):
            slots=[v<<(j*n*n) for j in range(3+int(len(S)>=3)) for v in g]
            copies.append(slots+[1<<(4*n*n+j) for j in range(5)])
        if match(copies*6):stage=3
        else:
            copies=[]
            for g,(S,B) in zip(rows,items):
                layers=6+2*int(len(S)>=3)+int(len(S)>=4)
                slots=[v<<(j*n*n) for j in range(layers) for v in g]
                copies.append(slots+[1<<(9*n*n+j) for j in range(11)])
            if not match(copies*12):return 0
            stage=4
    assert match(full)
    return stage

def example():
    fs=([3,5,1,4,0,2,6],[0,3,2,5,4,3,2])
    words=list(old["shortest"](7,fs))
    assert len(words)==2
    for w in words:
        items=data(7,fs,w)
        assert len(items)==24 and max(len(S) for S,B in items)==5
        r=[sum(rank(f for S,B in items if x in S and len(S)>=k for f in B)
               for x in range(7)) for k in range(2,6)]
        assert r==[30,30,29,15] and not test(7,items)
        copies=[]
        for S,B in items:
            layers=20*(len(S)-1)//len(S)
            slots=[f<<(j*49+7*x) for j in range(layers) for f in B for x in S]
            copies.append(slots+[1<<(16*49+j) for j in range(19)])
        assert match(copies*20)
        assert match([[(f<<(7*x))^(f<<(7*S[0])) for f in B for x in S[1:]]
                      for S,B in items])
        print("example","".join(map(str,w)),r,flush=True)

if __name__=="__main__":
    example()
    for n in (3,4,5):
        seq=(combinations(product(range(n),repeat=n),2) if n<5 else
             lib["old"]["lib"]["samples"](n,random.Random(732)))
        counts=[0]*5
        for fs in seq:
            for w in islice(old["shortest"](n,fs),None if n<5 else 2):
                counts[test(n,data(n,fs,w))]+=1
        print(n,counts,flush=True)
    rng=random.Random(732)
    for n in range(6,11):
        counts=[0]*5
        missed=[0]*5
        for fs in lib["old"]["lib"]["samples"](n,rng):
            d=None
            for w in islice(old["shortest"](n,fs),2):
                if d is None:d=old["distances"](n,fs)
                _,a,nums=old["test"](n,fs,w,d)
                b=test(n,data(n,fs,w))
                if not b:print("miss",n,fs,w,flush=True)
                counts[b]+=1
                missed[b]+=nums[1]<a
        print(n,counts,missed,flush=True)
