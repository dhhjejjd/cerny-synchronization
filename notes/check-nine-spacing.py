"""Finite checks for nine-spacing.md. Standard Python 3 without -O."""
from functools import lru_cache
from itertools import combinations,permutations,product
from pathlib import Path
import runpy

old=runpy.run_path(str(Path(__file__).with_name("check-eight-cuts.py")))

@lru_cache(None)
def small_images(v,p,w):
    # Same incidence constraints as the eight-cut check. Only the
    # counts w at the vertices matter when filtering the pair sets.
    if sum(w)+2*p<3*v:return []
    cap=(48-sum(x.bit_length() for x in w))//3
    @lru_cache(None)
    def possible(i,left,budget):
        if budget<2*(v-i):return False
        if i==v:return left==0
        return any(possible(i+1,left-u,budget-max((w[i]+u).bit_length(),u-1))
                   for u in range(max(0,3-w[i]),min(v-1,left)+1))
    if not possible(0,2*p,cap):return []
    E=[(1<<x)+(1<<y) for x,y in combinations(range(v),2)]
    result=[]
    for P in combinations(E,p):
        u=[0]*v
        for e in P:
            u[(e&-e).bit_length()-1]+=1
            u[e.bit_length()-1]+=1
        if any(x+y<3 for x,y in zip(w,u)):continue
        if sum(max((x+y).bit_length(),y-1) for x,y in zip(w,u))<=cap:
            result.append(P)
    return result

def images():
    for v in range(3,8):
        count=0
        survivors=[]
        for a in range(1,10):
            p=9-a
            if not old["admissible"](v,a,p):continue
            for k in range(3,v+1):
                first=(1<<k)-1
                rest=[e for e in range(1<<v) if e!=first and e.bit_count()>=k]
                for A in combinations(rest,a-1):
                    H=(first,)+A
                    w=tuple(sum(e>>x&1 for e in H) for x in range(v))
                    if sum(3*max(2,q.bit_length())+q.bit_length() for q in w)>48:continue
                    for P in small_images(v,p,w):
                        count+=1
                        if old["order_bound"](v,H+P)>=9:continue
                        survivors.append((a,H,P))
                        assert all(e.bit_count()==3 for e in H)
                        if v==4:
                            assert a in (3,4)
                        else:
                            assert v==5 and a==1 and H==(7,)
                            assert any({e for e in P if e>>x&1}==
                                       {(1<<x)|(1<<y) for y in range(3) if y!=x}
                                       for x in range(3))
        print("images",v,count,len(survivors),flush=True)

V=tuple(range(4))
E=list(combinations(V,2))

def patterns(a):
    # Relabel by order of omission from the triples.
    triples=[tuple(x for x in V if x!=y) for y in range(4-a,4)]
    for pairs in permutations(E,9-a):
        S=triples+list(pairs)
        for b in range(a,10):
            # First b suffixes have rank two. A possible exception
            # has only exterior label 0, even on the four named states.
            choices=[None]
            if a==3:choices.extend(e for e in pairs[:b-a] if 0 not in e)
            for exc in choices:
                exterior=[tuple(x for x in V if x not in s) if s!=exc else (0,)
                          for s in S]
                # A state has at most one label, except for the one
                # possible overlap. Allow even that overlap when unused.
                missing=exc if a==3 else next(e for e in E if e not in pairs)
                masks=[0,1,2,4,8]
                if missing:masks.append(sum(1<<x for x in V if x not in missing))
                def block(i,t):
                    hits=[x for x in exterior[i] if t>>x&1]
                    assert len(hits)<=1
                    return (1 if i<b else hits[0]+1) if hits else 0
                T=[{t:block(i,t) for t in masks} for i in range(9)]
                if any(len({T[j][1<<x] for x in S[i]})==1
                       for i,j in combinations(range(9),2)):continue
                yield S,T,masks,b,exterior

def transition(S,T,masks,b,exterior,i):
    A,B=S[i],S[i+1]
    before=[T[i][1<<x] for x in V]
    forced={row[0] for row in exterior if len(row)==1}
    for f in product(*[[1<<y for y in B] if x in A else masks for x in V]):
        if len({f[x] for x in A})!=len(B):continue
        after=[T[i+1][t] for t in f]
        if any((before[x]==before[y])!=(after[x]==after[y]) for x,y in E):continue
        # The interval maps all of Q into exactly two target blocks
        # at the rank increase. Both are seen on V.
        if i+1==b and any(T[i+1][1<<x] not in after for x in forced):continue
        if any(len({T[l][f[x]] for x in S[j]})==1
               for j in range(7) for l in range(j+2,9)):continue
        return True
    return False

def spacing():
    for a in (3,4):
        counts=[0]*9
        for args in patterns(a):
            counts[0]+=1
            for i in range(8):
                if not transition(*args,i):break
                counts[i+1]+=1
        print("spacing",a,counts,flush=True)
        assert counts[-1]==0

if __name__=="__main__":
    images()
    spacing()
