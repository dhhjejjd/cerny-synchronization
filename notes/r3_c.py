"""Two consecutive rank drops, using only shortest pair mergers."""
from itertools import combinations
from functools import lru_cache
from collections import deque

def trace(maps):
    n=len(maps[0])
    Q=tuple(range(n))
    def step(s,f):
        return tuple(sorted({f[x] for x in s}))
    @lru_cache(None)
    def pairdist(p):
        todo=deque([(p,0)]);seen={p}
        while todo:
            s,d=todo.popleft()
            if len(s)==1:return d
            for f in maps:
                t=step(s,f)
                if t not in seen:seen.add(t);todo.append((t,d+1))
        raise ValueError('not synchronizing')
    def first(S):
        return min(pairdist(p) for p in combinations(S,2))
    def options(S):
        result=[]
        for p in combinations(S,2):
            todo=[(p,S)]
            while todo:
                q,t=todo.pop()
                if len(q)==1:
                    fee=first(t) if len(t)==len(S)-1 and len(t)>1 else 0
                    result.append((pairdist(p),t,fee))
                else:
                    for f in maps:
                        u=step(q,f)
                        if pairdist(u)==pairdist(q)-1:todo.append((u,step(t,f)))
        return result
    one={r:max(map(first,combinations(Q,r))) for r in range(2,n+1)}
    two={r:max(min(a+b for a,_,b in options(S)) for S in combinations(Q,r))
         for r in range(3,n+1)}
    budget=[0,0]
    for r in range(2,n+1):
        terms=[budget[-1]+one[r]]
        if r>=3:terms.append(budget[-2]+two[r])
        budget.append(min(terms))
    @lru_cache(None)
    def coupled(s):
        if len(s)==1:
            return 0
        return min(a+coupled(t) for a,t,_ in options(s))
    layers=[]
    for h in range(one[2]+1):
        parts=[{i} for i in Q]
        for p in combinations(Q,2):
            if pairdist(p)<=h:continue
            groups=[g for g in parts if g.intersection(p)]
            for g in groups:parts.remove(g)
            parts.append(set.union(*groups))
        layers.append(len(parts))
    return one,two,budget[-1],layers,coupled(Q),[(s,first(s),options(s)) for s in combinations(Q,3)] if n==4 else []

if __name__=='__main__':
    for n in range(3,9):
        z=trace(((1,)+tuple(range(1,n)),tuple(range(1,n))+(0,)))
        print('C',n,z if n==4 else z[:5])
    for fs in [((0,0,1,3),(3,1,3,2)),((4,0,2,2,0),(0,3,4,0,1))]:
        print('regression',trace(fs)[:5])
