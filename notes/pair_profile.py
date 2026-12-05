"""Pair-only layer budget and an independent subset BFS comparison."""
from itertools import combinations
from collections import deque
from audit import reverse


def profile(maps):
    n = len(maps[0])
    pairs = list(combinations(range(n), 2))
    pred = {p: [] for p in pairs}
    pred[()] = []
    for p in pairs:
        for f in maps:
            target = tuple(sorted({f[q] for q in p}))
            pred[target if len(target)==2 else ()].append(p)
    d = {(): 0}
    todo = deque([()])
    while todo:
        p = todo.popleft()
        for prev in pred[p]:
            if prev not in d:
                d[prev] = d[p]+1
                todo.append(prev)
    costs = [max(min(d[p] for p in combinations(S,2))
                 for S in combinations(range(n),k)) for k in range(2,n+1)]
    actual = reverse(maps)[(1<<n)-1]
    assert actual <= sum(costs)
    return actual, costs, sum(costs)


if __name__ == '__main__':
    for n in range(3,10):
        print('C',n,profile(((1,)+tuple(range(1,n)),tuple(range(1,n))+(0,))))
    for maps in [((0,0,1,3),(3,1,3,2)),((4,0,2,2,0),(0,3,4,0,1)),
                 ((5,3,5,4,1,0,0),(1,6,0,4,3,2,1))]:
        print('regression',maps,profile(maps))
