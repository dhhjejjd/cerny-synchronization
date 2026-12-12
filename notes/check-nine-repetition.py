"""Python 3 with z3-solver, assertions enabled."""
from itertools import product,combinations
from collections import Counter
from pathlib import Path
import runpy
import z3 as z

previous=runpy.run_path(str(Path(__file__).with_name("check-nine-spacing.py")))
V=range(4)
edges=list(combinations(V,2))

def requirements(args,i,j):
    """Candidate sets of intervals replaceable by the word from cut i to j."""
    S,T,masks,b,ext=args
    A,B=S[i],S[j]
    before=[T[i][1<<x] for x in V]
    for f in product(*[[1<<y for y in B] if x in A else masks for x in V]):
        if len({f[x] for x in A})!=len(B):continue
        after=[T[j][t] for t in f]
        if any((before[x]==before[y])!=(after[x]==after[y]) for x,y in edges):continue
        # T_j after the interval hits every used block already on V.
        possible=[t for t in masks if T[j][t] in after]
        need=set()
        for l in range(9):
            if len({T[l][t] for t in possible})==1:need.add((-1,l))
            for k in range(l):
                if len({T[l][f[x]] for x in S[k]})==1:
                    need.add((k,l))
                    break  # The earliest k gives the strongest length bound.
        yield need

def options(args,i):
    choices=set()
    for need in requirements(args,i,i+1):
        strict=weak=0
        for k,l in need:
            bits=(1<<l)-(1<<max(k,0))
            if l-k>1:strict|=bits
            else:weak|=bits
        if not strict>>i&1:choices.add((strict,weak))
    return choices

def tiers(args,a):
    # For each reachable set of gap indices, record maximum tier count,
    # whether all tiers can have diameter <=1, and whether every tier
    # can avoid mixing a triple-to-triple gap with a pair-to-pair gap.
    lists=[options(args,i) for i in range(8)]
    dp={0:(0,True,True)}
    for smaller in range(255):
        if smaller not in dp:continue
        level,near,separate=dp[smaller]
        ready={i:[weak for strict,weak in L if not strict&~smaller]
               for i,L in enumerate(lists) if not smaller>>i&1}
        pool=sum(1<<i for i,L in ready.items() if L)
        add=pool
        while add:
            new=smaller|add
            if all(not add>>i&1 or any(not weak&~new for weak in L)
                   for i,L in ready.items()):
                h,u,v=dp.get(new,(0,False,False))
                diameter=add.bit_length()-(add&-add).bit_length()
                mixed=bool(add&((1<<(a-1))-1) and add>>a)
                dp[new]=(max(h,level+1),u or (near and diameter<=1),
                         v or (separate and not mixed))
            add=(add-1)&pool
    return dp.get(255,(0,False,False))

def time_check(args):
    # Exact length constraints only. Index -1 is the beginning of the word.
    t=[z.Real("t%d"%i) for i in range(9)]+[z.RealVal(0)]
    s=z.SolverFor("QF_LRA")
    s.add(t[0]>0,*[t[i+1]>t[i] for i in range(8)])
    for i,j in [(i,i+1) for i in range(8)]+[(4,6)]:
        s.add(z.Or(*[z.And(*[t[j]-t[i]>=t[l]-t[k] for k,l in need])
                     for need in requirements(args,i,j)]))
    return s.check()

def check():
    print("Z3",z.get_version_string(),flush=True)
    for a in (3,4):
        histogram=Counter()
        survivors=[]
        for args in previous["patterns"](a):
            h,near,separate=tiers(args,a)
            histogram[h]+=1
            assert not near
            if separate:
                S,T,masks,b,ext=args
                result=time_check(args)
                print("separate",a,S[a:],b,result,flush=True)
                if a==3:
                    assert result==z.unsat
                else:
                    assert result==z.sat
                    survivors.append(S[a:])
                    assert b==4 and 12 in masks
                    assert not tiers((S,T,[0,1,2,4,8],b,ext),a)[2]
        print(a,sorted(histogram.items()),flush=True)
        assert max(histogram)<=(5 if a==3 else 7)
        if a==4:assert survivors==[[(0,3),(0,2),(1,3),(2,3),(1,2)]]

if __name__=="__main__":
    check()
