"""Exact checks for binary-filtration.md, Python 3.10+ with assertions."""
from collections import deque
from itertools import combinations, product
from math import gcd


def rank(rows):
    pivots = {}
    for v in rows:
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in pivots:
                pivots[i] = v
                break
            w = pivots[i]
            v = [x*w[i]-v[i]*y for x,y in zip(v,w)]
            g = gcd(*v)
            if g:
                v = [x//g for x in v]
    return len(pivots)


def arithmetic(n,r,d):
    return 1+(n-2)*d+sum(min(n-2,2**j-2) for j in range(2,n-r+1))


def check(A):
    n = len(A[0])
    full = (1<<n)-1
    rev = [[] for _ in range(full+1)]
    changed = set()
    for a in A:
        for S in range(1,full+1):
            T = sum(1<<i for i,x in enumerate(a) if S>>x&1)
            rev[T].append(S)
            if T.bit_count()!=S.bit_count():
                changed.add(S)

    def bfs(starts):
        dist = dict.fromkeys(starts,0)
        todo = deque(dist)
        while todo:
            T = todo.popleft()
            for S in rev[T]:
                if S not in dist:
                    dist[S] = dist[T]+1
                    todo.append(S)
        return dist

    reset = bfs([full])
    if any(1<<i not in reset for i in range(n)):
        return False
    rt = min(reset[1<<i] for i in range(n))
    first = bfs(changed)
    expand = {}
    for k in range(1,n):
        D = bfs(S for S in range(1,full+1) if S.bit_count()>k)
        expand.update({S:D[S] for S in range(1,full) if S.bit_count()==k})
    d = max(expand[S] for S in changed)
    assert all(expand[S]<=d+first[S] for S in expand)
    r = rank([[a.count(i)-1 for i in range(n)] for a in A])
    exact = 1+(n-2)*d
    for i in range(1,n-r+1):
        count = len({S.bit_count() for S in first if S.bit_count()>=2 and first[S]>=i})
        assert count<=min(n-2,2**(n-r-i+1)-2)
        exact += count
    assert rt<=exact<=arithmetic(n,r,d)
    return True


def family(m):
    n = 2**(m+2)
    g = [(i+1)%(2*m) if i<2*m else i for i in range(n)]
    f = list(range(n))
    f[0],f[m] = 2*m,0
    for i in range(2*m,n):
        f[i] = (i+1)%n
    h = [0]*n
    for y in f:
        h[y] += 1
    assert [i for i,x in enumerate(h) if x!=1]==[0,m]
    assert h[0]==2 and h[m]==0
    edge = (f[0],f[m])
    seen = set()
    for _ in range(2*m):
        seen.add(edge)
        edge = tuple(g[x] for x in edge)
    assert seen=={(2*m,j) for j in range(2*m)}
    tail = [2*m]
    for _ in range(2*m,n):
        tail.append(f[tail[-1]])
    assert tail==list(range(2*m,n))+[0]
    reached = {m}
    for _ in range(m):
        assert 0 not in reached
        reached |= {i for i in range(n) if f[i] in reached or g[i] in reached}
    assert 0 in reached
    assert arithmetic(n,1,m+1)==(n-1)**2-2*m-2


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    for n in (2,3,4):
        count = sum(check(A) for A in combinations(product(range(n),repeat=n),2))
        print(n,'strongly connected synchronizing pairs',count)
    for m in range(2,11):
        family(m)
    print('family passed')

