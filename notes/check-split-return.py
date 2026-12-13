"""Python 3.10+. Exact exhaustive tests for split-return.md."""
from collections import deque,Counter
from itertools import combinations,product
from math import comb

def distances(rev,targets):
    d=dict.fromkeys(targets,0)
    q=deque(d)
    while q:
        v=q.popleft()
        for u in rev[v]:
            if u not in d:
                d[u]=d[v]+1
                q.append(u)
    return d

def check(n):
    Q=(1<<n)-1
    states=[1<<i for i in range(n)]
    pairs=[x|y for x,y in combinations(states,2)]
    images=[]
    for a in product(states,repeat=n):
        row=[0]
        for x in a:
            row += [z|x for z in row]
        images.append(row)
    stats=Counter()
    for A in combinations(images,2):
        rev=[[] for _ in range(Q+1)]
        for a in A:
            for S,T in enumerate(a): rev[T].append(S)
        D=distances(rev,states)
        qualifies=False
        for H in range(1,Q):
            k=H.bit_count()
            m=n-k
            cross=[p for p in pairs if p&H and p&~H]
            E=distances(rev,[x for x in states if x&H])
            if any(p not in E for p in cross): continue
            d=max(E[p] for p in cross)
            separate=distances(rev,cross)
            stuck=set(pairs)-separate.keys()
            if not stuck<=D.keys(): continue
            F=len(stuck)
            b=max(1+sum(bool(p&x) for p in stuck) for x in states if x&H)
            for S in range(1,Q+1):
                if S&~H or S.bit_count()<2: continue
                ps=[p for p in pairs if p&S==p]
                if all(p in stuck for p in ps):
                    assert D[S]<=sum(F+1-comb(r,2) for r in range(2,S.bit_count()+1))
                else:
                    assert min(separate[p] for p in ps if p in separate)<=n-S.bit_count()
            bound=max((n-t)*d+sum(n-r for r in range(t+1,k+1))
                      +(t-1)*(F+1)-comb(t+1,3) for t in range(1,b+1))
            assert D[Q]<=bound
            stats['tested']+=1
            if d<=m and (b==1 or F<=2*n-3):
                assert bound<=(n-1)**2
                stats['square']+=1
                qualifies=True
                if b>1: stats['terminal']+=1
        stats['automata']+=qualifies
    print(n,stats)

if __name__=='__main__':
    if not __debug__: raise RuntimeError('enable assertions')
    for n in (2,3,4): check(n)
def cycle_test(n):
    Q=(1<<n)-1
    rev=[[] for _ in range(Q+1)]
    for S in range(1,Q+1):
        rev[((S<<1)&Q)|(S>>(n-1))].append(S)
        rev[(S&(Q>>1))|(S>>(n-1))].append(S)
    best=n*n
    for H in range(1,Q):
        E=distances(rev,[1<<i for i in range(n) if H>>i&1])
        d=max(E[(1<<i)|(1<<j)] for i in range(n) for j in range(n)
              if (H>>i&1) and not (H>>j&1))
        best=min(best,d-(n-H.bit_count()))
    print('cycle',n,'minimum excess',best)
    assert best>0

if __name__=='__main__':
    for n in range(5,10): cycle_test(n)
