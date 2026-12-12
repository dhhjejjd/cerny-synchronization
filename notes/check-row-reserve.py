"""Run with Python 3 without -O, beside check-separated-pairs.py."""
from pathlib import Path
from itertools import combinations,product,islice
import runpy,random
lib=runpy.run_path(str(Path(__file__).with_name("check-separated-pairs.py")))
distances,cuts,shortest=map(lib.get,("distances","cuts","shortest"))

def rank(vectors):
    piv={}
    for v in vectors:
        while v:
            i=v.bit_length()
            if i not in piv:
                piv[i]=v
                break
            v^=piv[i]
    return len(piv)

def local_loss(n,edges,tight,S):
    # At each outside vertex normalize the only possible nonzero
    # local relation by setting its coefficient sum to one.
    outside=sorted(set(range(n))-set(S))
    mask=(1<<n)-1
    patterns=[]
    for x in outside:
        used=covered=0
        for j,((a,b),v) in enumerate(zip(edges,tight)):
            if x not in (a,b):continue
            if not (covered>>(a+b-x))&1:
                used |= 1<<j
                covered ^= mask ^ ((v>>(n*x))&mask)
        if covered==mask:patterns.append((x,used))
    constraints=[]
    for j,(a,b) in enumerate(edges):
        if a in outside and b in outside:
            constraints.append(sum(1<<k for k,(x,p) in enumerate(patterns)
                                   if x in (a,b) and (p>>j)&1))
    return len(patterns)-rank(constraints)

def admitted(scores):
    a=0
    for x in sorted(scores):
        if x>a:a+=1
    return a

def test(n,fs,w,d):
    P,T=cuts(n,fs,w)
    early=[]
    edges=[]
    tight=[]
    for i in range(1,len(w)):
        S=sorted(set(P[i]))
        p=next((p for p in combinations(S,2) if d[p]==len(w)-i),None)
        t=T[i]
        B=[sum(1<<z for z in range(n) if t[z]==a)
           for a in sorted(set(t)-{t[S[0]]})]
        if p is None:
            assert not edges
            early.append((S,B))
        else:
            x,y=p
            edges.append(p)
            tight.append((sum(B)<<(n*x)) | (sum(B)<<(n*y)))
    m=len(edges)
    binary_ok=rank(tight)==m
    simple,graph,quot=[],[],[]
    for S,B in early:
        b=len(B)
        cap=(len(S)-1)*b
        simple.append(max(0,cap-(n-len(S))))
        outside=sum(((1<<n)-1)<<(n*x) for x in set(range(n))-set(S))
        inside=sum(x in S and y in S for x,y in edges)
        loss=m-inside-rank(v & outside for v in tight)
        assert 0<=loss<=n-len(S)
        assert loss==local_loss(n,edges,tight,S)
        graph.append(max(0,cap-loss))
        assert graph[-1]>=simple[-1]
        cols=[(a<<(n*x)) | (a<<(n*S[0])) for a in B for x in S[1:]]
        if binary_ok:
            quot.append(rank(tight+cols)-m)
    nums=[admitted(simple),admitted(graph),admitted(quot) if binary_ok else -1]
    return m,len(early),nums

if __name__=="__main__":
    rng=random.Random(732)
    for n in (2,3,4,6,7,8,9,10):
        seq=combinations(product(range(n),repeat=n),2) if n<=4 else lib["old"]["lib"]["samples"](n,rng)
        words=already=bad=0
        full=[0]*3
        for fs in seq:
            d=None
            for w in islice(shortest(n,fs),None if n<=4 else 2):
                if d is None:d=distances(n,fs)
                m,a,nums=test(n,fs,w,d)
                words+=1
                already+=int(a==0)
                bad+=int(nums[-1]<0)
                for j,v in enumerate(nums):full[j]+=int(v==a)
        print(n,words,already,bad,full,flush=True)
    for n in (6,8,10,12,16,20,30):
        fs=(tuple(range(1,n))+(0,),tuple(range(n-1))+(0,))
        w=(1,)+((0,)*(n-1)+(1,))*(n-2)
        print("classical",n,test(n,fs,w,distances(n,fs)),flush=True)
