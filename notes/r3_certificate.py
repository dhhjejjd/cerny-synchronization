"""Layer certificate and shortest pair-segment certificate for the four-state obstruction."""
from collections import deque
from functools import lru_cache
from itertools import combinations
import json

maps = ((0,2,1,1),(2,3,1,0))


def image(s, a):
    return tuple(sorted({maps[a][x] for x in s}))


@lru_cache(None)
def shortest(s):
    queue = deque([(s, '')])
    seen = {s}
    while queue:
        t,w = queue.popleft()
        if len(t)==1:
            return w
        for a,letter in enumerate('ab'):
            v = image(t,a)
            if v not in seen:
                queue.append((v,w+letter))
                seen.add(v)


def segments(p,s):
    if len(p)==1:
        yield '',s
    else:
        for a,letter in enumerate('ab'):
            q = image(p,a)
            if len(shortest(q))+1==len(shortest(p)):
                for tail,t in segments(q,image(s,a)):
                    yield letter+tail,t


@lru_cache(None)
def optimum(s):
    if len(s)==1:
        return ''
    candidates = (w+optimum(t) for p in combinations(s,2) for w,t in segments(p,s))
    return min(candidates,key=lambda w:(len(w),w))


if __name__=='__main__':
    states = tuple(range(4))
    rows=[]
    for r in range(1,5):
        for s in combinations(states,r):
            w = shortest(s)
            assert all(len(w)<=1+len(shortest(image(s,a))) for a in range(2))
            rows.append(dict(S=s,d=len(w),w=w,G=len(optimum(s)),segments_word=optimum(s)))
    assert (len(shortest(states)),len(optimum(states)))==(7,8)
    print(json.dumps(dict(maps=maps,subsets=rows),indent=2))
