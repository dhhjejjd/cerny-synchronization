"""Independent finite regressions for the cross-rank inequality (not its proof)."""
from collections import deque
from itertools import combinations
from math import comb


def distances(pred, sources):
    q = deque(sources)
    dist = dict.fromkeys(q, 0)
    while q:
        x = q.popleft()
        for y in pred[x]:
            if y not in dist:
                dist[y] = dist[x]+1
                q.append(y)
    return dist


def check(letters):
    n = len(letters[0])
    masks = range(1, 1 << n)
    pred = {m: [] for m in masks}
    for m in masks:
        for a in letters:
            target = 0
            for i in range(n):
                if m >> i & 1:
                    target |= 1 << a[i]
            pred[target].append(m)
    reset = distances(pred, [1 << i for i in range(n)])
    stage = {}
    for j in range(2, n+1):
        drop = distances(pred, [m for m in masks if m.bit_count() < j])
        stage[j] = max(drop[m] for m in masks if m.bit_count() == j)
    for h in range(max(reset[m] for m in masks if m.bit_count()==2)+1):
        edges = {m for m in masks if m.bit_count()==2 and reset[m]>h}
        triangles = sum(all((1 << x | 1 << y) in edges for x,y in combinations(t,2))
                        for t in combinations(range(n),3))
        excess = sum(max(0,stage[j]-h) for j in range(3,n+1))
        assert excess <= triangles
        assert reset[(1<<n)-1] <= len(edges)+triangles+sum(
            min(h,comb(n-j+2,2)) for j in range(2,n+1))
    print(n, reset[(1<<n)-1], stage)


for size in range(3,11):
    check(([1]+list(range(1,size)),[(i+1)%size for i in range(size)]))
check(((0,3,3,1,4),(0,2,1,3,4),(1,0,2,4,3)))
