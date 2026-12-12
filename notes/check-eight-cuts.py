"""Finite part of eight-cuts.md. Standard Python 3, assertions enabled."""
from itertools import combinations
from math import comb
from functools import lru_cache

def admissible(v,a,p):
    if p>comb(v,2) or a>2**v-1-v-comb(v,2):return False
    if 2*a.bit_length()>=a+p:return False
    # Each state sees u pair images and w larger images. Keep all
    # reachable totals of pair incidences, larger incidences (capped)
    # and six times the lower bound, using each state once.
    cap=6*(a+p-1)
    totals={(0,0,0)}
    options=[(u,w,3*max((u+w).bit_length(),u-1)+w.bit_length())
             for u in range(min(v-1,p)+1) for w in range(a+1) if u+w>=3]
    for _ in range(v):
        totals={(i+u,min(3*a,j+w),s+c) for i,j,s in totals for u,w,c in options
                if i+u<=2*p and s+c<=cap}
    return any(i==2*p and j==3*a for i,j,s in totals)

def order_bound(v,S):
    stars=[[e for e in S if e>>x&1] for x in range(v)]
    @lru_cache(None)
    def solve(mask):
        ans=0
        for x in range(v):
            if not mask>>x&1:continue
            prev=mask^(1<<x)
            L=[e for e in stars[x] if e&prev]
            gain=max(len(L).bit_length(),sum(e.bit_count()==2 for e in L)-1)
            ans=max(ans,gain+solve(prev))
        return ans
    return solve((1<<v)-1)

def families(v,a,p):
    V=range(v)
    def subsets(k):
        return [sum(1<<x for x in U) for U in combinations(V,k)]
    pairs=subsets(2)
    for k in range(3,v+1):
        # Relabel one smallest large image as the first k states.
        first=(1<<k)-1
        rest=[e for j in range(k,v+1) for e in subsets(j) if e!=first]
        for A in combinations(rest,a-1):
            big=(first,)+A
            d=[sum(e>>x&1 for e in big) for x in V]
            if sum(d)+2*p<3*v:continue
            if sum(3*max(2,t.bit_length())+t.bit_length() for t in d)>6*(a+p-1):continue
            for B in combinations(pairs,p):
                u=[0]*v
                for e in B:
                    u[(e&-e).bit_length()-1]+=1
                    u[e.bit_length()-1]+=1
                if any(t+w<3 for t,w in zip(u,d)):continue
                if sum(3*max((t+w).bit_length(),t-1)+w.bit_length()
                       for t,w in zip(u,d))>6*(a+p-1):continue
                yield big+B

if __name__=="__main__":
    for m in range(1,9):
        count=cases=0
        for v in range(3,m-1):
            for a in range(1,m+1):
                if not admissible(v,a,m-a):continue
                cases+=1
                for S in families(v,a,m-a):
                    assert len(set(S))==m
                    assert order_bound(v,S)>=m,(m,v,S)
                    count+=1
        print(m,cases,count,flush=True)
    S=(7,11,13,3,5,9,6,10,12)
    assert order_bound(4,S)==8
    print("nine-image order bound",order_bound(4,S))

    # A sharp example for interval deletion. Images shrink only at
    # the beginning, at the transition to pairs, and at the end.
    Q=set(range(4))
    images=[Q]+[{x for x in Q if e>>x&1} for e in S]+[{0}]
    letters=[]
    for U,V in zip(images,images[1:]):
        f=[None]*4
        for A,B in ((U,V),(Q-U,Q-V)):
            for i,x in enumerate(sorted(A)):
                f[x]=sorted(B)[i%len(B)]
        letters.append(tuple(f))
    from pathlib import Path
    import runpy
    lib=runpy.run_path(str(Path(__file__).with_name("check-shortest-cuts.py")))
    P,T=lib["cuts"](4,letters,range(10))
    assert list(map(set,P))==images
    assert all(len({T[j][x] for x in images[i]})>1
               for i,j in combinations(range(11),2))
    for i in range(1,10):
        assert len(set(T[i]))==5-len(images[i])
    short=next(lib["shortest"](4,letters))
    assert len(short)<10
    print("letters",letters,"shorter reset",short)
