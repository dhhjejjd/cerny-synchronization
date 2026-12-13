"""Checks for first-witness-delay.md. Standard library, without -O."""
from collections import deque


def check(k, sheets, exhaustive=False):
    m = 2*k+1
    n = m*sheets
    Q = list(range(n))
    A = [-x % n for x in Q]
    B = [(1-x) % n for x in Q]
    f = [x-1 if x % m == 1 else x for x in Q]
    f[k],f[k+1] = k+1,k
    def push(v,a):
        out = [0]*n
        for i,x in enumerate(a):
            out[x] += v[i]
        return tuple(out)
    def imb(word):
        v = (1,)*n
        for a in word:
            v = push(v,a)
        return [x-1 for x in v]
    u = [A,B]*(k-1)
    triples = [imb(w) for w in ([f]+u+[f], [f,B], [f,B]+u)]
    assert [sum(v) for v in zip(*triples)] == [
        int(i==k)-int(i==k+1) for i in Q]
    minus = imb([f,B]+u+[f])
    assert [x+y for x,y in zip(minus,triples[0])] == [2*x for x in imb([f])]
    seen = layer = {(1,)*n}
    for _ in range(1,m-1):
        new = {push(v,a) for v in layer for a in (A,B,f)}-seen
        assert all(v==v[m:]+v[:m] for v in new)
        seen |= new
        layer = new
    print('n', n, 'first cost', m-1, 'earlier distributions', len(seen))
    if not exhaustive:
        return

    # Direct inverse-subset BFS for minimum expansion time of every target.
    rev = [[] for _ in range(1<<n)]
    for a in (A,B,f):
        pre = [0]*n
        for i,j in enumerate(a):
            pre[j] |= 1<<i
        table = [0]*(1<<n)
        for S in range(1,1<<n):
            bit = S & -S
            T = table[S^bit] | pre[bit.bit_length()-1]
            table[S] = T
            rev[T].append(S)
    costs = [[0]*n for _ in Q]
    maxflat = 0
    for size in range(1,n):
        dist = [-1]*(1<<n)
        todo = deque()
        for S in range(1,1<<n):
            if S.bit_count()>size:
                dist[S] = 0
                todo.append(S)
        while todo:
            T = todo.popleft()
            for S in rev[T]:
                if dist[S]<0:
                    dist[S] = dist[T]+1
                    todo.append(S)
        for S in range(1,1<<n):
            if S.bit_count()!=size:
                continue
            d = dist[S]
            assert 0<d<=n-1
            counts = [sum((S>>j)&1 for j in range(i,n,m)) for i in range(m)]
            if len(set(counts))==1:
                assert d>=m-1,(S,d,counts,bin(S))
                maxflat = max(maxflat,d)
            else:
                assert d<=m
            for x in Q:
                if not (S>>x)&1:
                    for y in Q:
                        if (S>>y)&1:
                            costs[x][y] = max(costs[x][y],d)
    assert min(costs[x][y] for x in Q for y in Q if x!=y)==m-1
    assert costs[k+1][k]==m-1
    print('all targets', (1<<n)-2, 'max balanced time',maxflat)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    for sheets in (2,3):
        for k in range(3,8):
            check(k,sheets, sheets==2 and k==3)



