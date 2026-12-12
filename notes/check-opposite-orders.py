"""Binary ordered-row certificates. Run with Python 3, assertions enabled."""
import itertools,random,runpy
from pathlib import Path
from fractions import Fraction
from collections import Counter
m=runpy.run_path(str(Path(__file__).with_name("check-row-slots.py")))
rank,data,shortest=m["rank"],m["data"],m["old"]["shortest"]
basis,reduce_by=m["lib"]["basis"],m["lib"]["reduce_by"]

def groups(n,I,p):
    return [[f<<(n*x) for x in S if x!=min(S,key=p.index) for f in B] for S,B in I]

def certificate(n,I,p):
    G=groups(n,I,p)
    sol=[]
    for i in range(len(G)):
        piv=basis(sol)
        parent={i:None}
        queue=[i]
        end=None
        for j in queue:
            for v in G[j]:
                rem,c=reduce_by(piv,v)
                if rem:
                    end=(j,v)
                    break
                while c:
                    k=(c&-c).bit_length()-1
                    c^=1<<k
                    if k not in parent:
                        parent[k]=(j,v)
                        queue.append(k)
            if end:break
        if not end:
            # A deficient set of lists for this order.
            assert rank(v for j in queue for v in G[j])<len(queue)
            return False
        sol.append(0)
        while end:
            j,v=end
            sol[j]=v
            end=parent[j]
    assert rank(sol)==len(I)
    lifted=[]
    for v,g,(S,B) in zip(sol,G,I):
        assert v in g
        x=(v.bit_length()-1)//n
        f=v>>(n*x)
        y=min(S,key=p.index)
        assert f in B and x in S and x!=y
        lifted.append(v^(f<<(n*y)))
    assert rank(lifted)==len(I)
    return True

def examples():
    star=[([0,1],[4]),([0,2],[2]),([0,3],[6])]
    assert sum(not certificate(4,star,p) for p in itertools.permutations(range(4)))==6
    fs=([3,5,1,4,0,2],[0,3,2,5,4,3])
    words=list(shortest(6,fs))
    assert len(words)==2
    for w in words:
        I=data(6,fs,w)
        hist=Counter()
        bad=set()
        for p in itertools.permutations(range(6)):
            r=rank(v for g in groups(6,I,p) for v in g)
            ok=certificate(6,I,p)
            hist[r,ok]+=1
            if not ok:bad.add(p)
        assert hist=={(24,True):648,(23,False):72}
        assert not any(p[::-1] in bad for p in bad)
        W=sum(Fraction(sum(rank(f for S,B in I if x in S and len(S)>=k for f in B)
                           for x in range(6)),k*(k-1)) for k in range(2,6))
        assert W==Fraction(139,6)
        print("".join(map(str,w)),hist,W,flush=True)

def sample():
    rng=random.Random(732)
    for n in (3,4,5,6,7,8,9,10):
        seq=(itertools.combinations(itertools.product(range(n),repeat=n),2) if n<5
             else m["lib"]["old"]["lib"]["samples"](n,random.Random(732) if n==5 else rng))
        counts=[0,0,0]
        p=tuple(range(n))
        for fs in seq:
            for w in itertools.islice(shortest(n,fs),None if n<5 else 2):
                I=data(n,fs,w)
                counts[0 if certificate(n,I,p) else 1 if certificate(n,I,p[::-1]) else 2]+=1
        print(n,counts,flush=True)
        assert counts[2]==0

if __name__=="__main__":
    examples()
    sample()
