"""Chain tests. Run with Python 3 without -O, from repository root."""
from itertools import combinations, product, islice
from pathlib import Path
import random, runpy
old=runpy.run_path(str(Path(__file__).with_name("check-tight-pairs.py")))
cuts,shortest,distances=(old[k] for k in ("cuts","shortest","distances"))

def fits(n, roots, pairs):
    # Contract the protected pairs. Test Rado's inequalities
    # via the union condition on all subfamilies.
    names=list(range(n))
    for x,y in pairs:
        names=[names[x] if z==names[y] else z for z in names]
    r=len(set(names))
    if len(roots)>r-int(bool(pairs)):return False
    masks=[sum(1<<a for a in {names[x] for x in R}) for R in roots]
    unions=[0]
    for b in masks:
        for j in range(len(unions)):
            u=unions[j]|b
            if j.bit_count()+1<r and u.bit_count()<j.bit_count()+2:
                return False
            unions.append(u)
    return True

def search(n,S,pairs,exact=False):
    # S is in time order. Process it backwards, keeping chain roots.
    def step(j,chains):
        if j<0:return chains
        for k,C in enumerate(chains):
            if S[C[-1]] < S[j]:
                new=chains.copy()
                new[k]=C+[j]
                ans=step(j-1,new)
                if ans is not None or not exact:return ans
        if fits(n,[S[C[0]] for C in chains]+[S[j]],pairs):
            return step(j-1,chains+[[j]])
        return None
    return step(len(S)-1,[])

def test(n,fs,w,d,exact):
    P,T=cuts(n,fs,w)
    S=[set(p) for p in P[1:-1]]
    pairs=[]
    for i in reversed(range(len(S)+1)):
        C=search(n,S[:i],pairs,exact)
        if C is not None:
            assert sorted(j for c in C for j in c)==list(range(i))
            assert fits(n,[S[c[0]] for c in C],pairs)
            for c in C:
                for a,b in zip(c,c[1:]):
                    assert S[a]<S[b] and len({T[a+1][x] for x in S[b]})>=2
            if not pairs:return 0
            return 1 if C else 2
        if not i:break
        p=next((e for e in combinations(sorted(S[i-1]),2) if d[e]==len(w)-i),None)
        if p is None:break
        pairs.append(p)
    return 3

def cycle_check(n,fs,w):
    # Small exact search for a graph with one cycle. Keep the sum
    # of exterior indicators as an option as well as individual blocks.
    P,T=cuts(n,fs,w)
    S=[set(p) for p in P[1:-1]]
    def visit(j,chains):
        if j>=0:
            for k,C in enumerate(chains):
                if S[C[-1]]<S[j]:
                    new=chains.copy()
                    new[k]=C+[j]
                    if visit(j-1,new):return True
            return len(chains)<n and visit(j-1,chains+[[j]])
        choices=[list(combinations(sorted(S[c[0]]),2)) for c in chains]
        for edges in product(*choices):
            if len(set(edges))!=len(edges):continue
            rem=set(range(len(edges)))
            while True:
                flat=[v for i in rem for v in edges[i]]
                leaf=next((i for i in rem if any(flat.count(v)==1 for v in edges[i])),None)
                if leaf is None:break
                rem.remove(leaf)
            if not rem:return True
            if any(flat.count(v)!=2 for v in flat):continue
            # At most four vertices, hence at most one simple cycle.
            options=[]
            for k in sorted(rem):
                os=[]
                for j in chains[k]:
                    t=T[j+1]
                    base=t[next(iter(S[j]))]
                    blocks=[sum(1<<v for v in range(n) if t[v]==a)
                            for a in sorted(set(t)-{base})]
                    os.append(sorted(set(blocks+[sum(blocks)])))
                spans=[]
                for vs in product(*os):
                    span={0}
                    for v in vs:span |= {z^v for z in span}
                    if len(span)==1<<len(vs):spans.append(span)
                options.append(spans)
            if any(len(set.intersection(*ss))==1 for ss in product(*options)):
                return True
        return False
    assert n<=4
    return visit(len(S)-1,[])

def general_check(n,fs,w):
    # A zero sum of the chosen matrices is a vector-valued circulation.
    # For the small residual cases enumerate its possible edge values.
    P,T=cuts(n,fs,w)
    S=[set(p) for p in P[1:-1]]
    assert n<=4
    opts=[]
    for i,U in enumerate(S):
        t=T[i+1]
        blocks=[sum(1<<z for z in range(n) if t[z]==a)
                for a in sorted(set(t)-{t[next(iter(U))]})]
        opts.append(sorted(set(blocks+[sum(blocks)])))
    for edges in product(*(list(combinations(sorted(s),2)) for s in S)):
        if any(edges[i]==edges[j] and not S[j]<S[i] for i,j in combinations(range(len(S)),2)):continue
        for vals in product(*opts):
            spans={}
            for e,v in zip(edges,vals):
                span=spans.setdefault(e,{0})
                if v in span:break
                span |= {a^v for a in span}
            else:
                for flow in product(*spans.values()):
                    if not any(flow):continue
                    div=[0]*n
                    for (x,y),z in zip(spans,flow):
                        div[x]^=z
                        div[y]^=z
                    if not any(div):break
                else:return True
    return False

def sample_flow(n,fs,w):
    P,T=cuts(n,fs,w)
    S=[set(p) for p in P[1:-1]]
    # Bounded backtracking. Reject a branch on a nonzero circulation.
    last={}
    piv={}
    budget=5000
    def step(i):
        nonlocal budget
        if i<0:return True
        budget-=1
        t=T[i+1]
        fsums=[sum(1<<z for z in range(n) if t[z]==a)
               for a in sorted(set(t)-{t[next(iter(S[i]))]})]
        for x,y in sorted(combinations(sorted(S[i]),2),key=lambda e:e not in last):
            prev=last.get((x,y))
            if prev is not None and not prev<S[i]:continue
            for b in dict.fromkeys(fsums+[sum(fsums)]):
                if budget<=0:return False
                v=(b<<(n*x)) | (b<<(n*y))
                while v and v.bit_length() in piv:v ^= piv[v.bit_length()]
                if v:
                    piv[v.bit_length()]=v
                    last[x,y]=S[i]
                    if step(i-1):return True
                    del piv[v.bit_length()]
                    if prev is None:del last[x,y]
                    else:last[x,y]=prev
        return False
    return step(len(S)-1)

rep=runpy.run_path(str(Path(__file__).with_name("check-separated-pairs.py")))["representatives"]

def reassign(n,fs,w):
    P,T=cuts(n,fs,w)
    S=[set(p) for p in P[1:-1]]
    rng=random.Random(171)
    for trial in range(250):
        last={}
        groups=[]
        for i in range(len(S)-1,-1,-1):
            allowed=[e for e in combinations(sorted(S[i]),2)
                     if e not in last or last[e]<S[i]]
            if not allowed:break
            rng.shuffle(allowed)
            if trial%3!=2:allowed.sort(key=lambda e:(e in last)==bool(trial%3))
            x,y=allowed[0]
            last[x,y]=S[i]
            t=T[i+1]
            blocks=[sum(1<<z for z in range(n) if t[z]==a)
                    for a in sorted(set(t)-{t[x]})]
            groups.append([(b<<(n*x)) | (b<<(n*y)) for b in blocks])
        else:
            try:
                rep(groups)
            except AssertionError as err:
                if str(err)!="no augmentation":raise
            else:return True
    return False

def classical(n):
    fs=(tuple(range(1,n))+(0,),tuple(range(n-1))+(0,))
    w=(1,)+((0,)*(n-1)+(1,))*(n-2)
    P,T=cuts(n,fs,w)
    roots=[]
    for x in range(n):
        seq=[i for i in range(1,len(w)) if x in P[i] and (x-1)%n not in P[i]]
        assert len(seq)==n-2
        assert all(set(P[j])<set(P[i]) for i,j in zip(seq,seq[1:]))
        assert set(P[seq[-1]])=={x,(x+1)%n}
        roots.append(set(P[seq[-1]]))
    assert fits(n,roots,[])

if __name__=="__main__":
    fs=((0,0,1,3),(3,0,0,1))
    assert list(shortest(4,fs))==[(0,0,1,1,0),(1,0,1,1,0)]
    for w in shortest(4,fs):
        assert test(4,fs,w,distances(4,fs),True)==3 and cycle_check(4,fs,w)
    for n in range(3,17):classical(n)
    print("classical 3..16 passed")
    rng=random.Random(732)
    for n in (2,3,4,6,7,8,9,10):
        seq=combinations(product(range(n),repeat=n),2) if n<=4 else old["lib"]["samples"](n,rng)
        counts=[0]*7
        for fs in seq:
            d=None
            for w in islice(shortest(n,fs),None if n<=4 else 2):
                if d is None:d=distances(n,fs)
                j=test(n,fs,w,d,n<=4)
                if j==3 and n<=4 and cycle_check(n,fs,w):j=4
                if j==3 and n<=4 and general_check(n,fs,w):j=5
                if j==3 and n>4 and sample_flow(n,fs,w):j=5
                if j==3 and n>4 and reassign(n,fs,w):j=6
                if j==3 and not counts[3]:print('open sample',fs,w)
                counts[j]+=1
        print(n,counts,flush=True)
