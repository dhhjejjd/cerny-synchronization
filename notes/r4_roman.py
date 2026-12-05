"""Independent certificate for Roman's 5-state, 3-letter automaton."""
from itertools import combinations, product
from collections import deque
from functools import cache
import json
F=((0,3,3,1,4),(0,2,1,3,4),(1,0,2,4,3))
Q=tuple(range(5))
def step(s,a):
    return tuple(sorted({F[a][x] for x in s}))
@cache
def optimal(s):
    todo=deque([(s,'')]);seen={s}
    while todo:
        t,w=todo.popleft()
        if len(t)==1:return w
        for a,c in enumerate('abc'):
            u=step(t,a)
            if u not in seen:seen.add(u);todo.append((u,w+c))
def segments(p,s):
    if len(p)==1:
        yield '',s
    else:
        for a,c in enumerate('abc'):
            t=step(p,a)
            if len(optimal(t))+1==len(optimal(p)):
                for u,v in segments(t,step(s,a)):yield c+u,v
@cache
def restricted(s):
    if len(s)==1:return ''
    return min((u+restricted(v) for p in combinations(s,2) for u,v in segments(p,s)),key=lambda w:(len(w),w))
if __name__=='__main__':
    partitions = [p for p in product(range(5),repeat=5) if p[0]==0 and all(p[i]<=1+max(p[:i]) for i in range(1,5))]
    congr=[p for p in partitions if all(p[i]!=p[j] or p[f[i]]==p[f[j]] for i,j in combinations(Q,2) for f in F)]
    assert len(congr)==2
    for x in Q:
        v={x}
        for _ in Q:v|={f[i] for f in F for i in v}
        assert len(v)==5
    rows=[dict(s=s,L=len(optimal(s)),w=optimal(s),G=len(restricted(s)),g=restricted(s)) for j in range(1,6) for s in combinations(Q,j)]
    assert (rows[-1]['L'],rows[-1]['G'])==(16,17)
    print(json.dumps(dict(maps=F,partitions=len(partitions),congruences=congr,subsets=rows),indent=2))
