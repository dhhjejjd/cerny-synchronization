"""Finite checks for the tail exchange bound. Python 3.10+."""
from collections import deque



def verify(n):
    full = (1 << n) - 1

    def shift(x, i):
        return ((x << i) & full) | (x >> (n-i))

    def pull(x):
        return shift(x, n-1), (x & ~1) | ((x >> 1) & 1)

    # Reverse BFS on all masks, even allowing singletons.
    back = [[] for _ in range(full+1)]
    for x in range(full+1):
        for y in pull(x):
            back[y].append(x)
    dist = {full: 0}
    q = deque([full])
    while q:
        y = q.popleft()
        for x in back[y]:
            if x not in dist:
                dist[x] = dist[y]+1
                q.append(x)

    dp = {0: 0}
    for k in range(n-1, 1, -1):
        h = n-k
        m = min(h, k)
        T = (h-1)*n+1

        def interval(i):
            return shift((1 << k)-1, i % n)

        def hole(i, r):
            return shift(((1 << (k+1))-1) ^ (1 << r), i)

        for i in range(1, n+1):
            assert dist[interval(i)] == T+i-1
        for r in range(1, k):
            assert dist[hole(0, r)] >= T
        # Minimize the number of k-set certifications in [T-n+1,T)
        # along any witness path. Allow all other steps for free.
        if m > 1:
            layer = [x for x in dist if x.bit_count() == k]
            costs = {x: 0 for x in layer if dist[x] <= T-n}
            for time in range(T-n+1, T+m-1):
                nxt = costs.copy()
                for x in layer:
                    for y in pull(x):
                        cost = (costs.get(y, n+1) if y.bit_count() == k
                                else 0 if dist.get(y, T+n) < time else n+1)
                        nxt[x] = min(nxt.get(x, n+1), cost+(time < T))
                costs = nxt
                t = time-T+1
                if t < 1:
                    continue
                # Consecutive interval differences identify coefficients.
                group = list(range(n))
                def join(i, j):
                    a, b = group[i], group[j]
                    group[:] = [a if z == b else z for z in group]
                for i in range(t+1, n):
                    join(i, (i+k) % n)
                M = max(k, h)
                u = (n-1-t)//m*m
                s = t+min(M, u)
                r = abs(M-u)
                assert 0 <= r < m and s+r < n
                assert s-t >= m and s >= M
                if r:
                    assert costs[hole(s, r)] >= s-t
                    join(s, s+r)
                assert group[t] == group[t+k]
                assert (r == 0) == (n % m == 0)

        # Relax to total phase counts, with the first unpaid slot
        # ranging over all positions reachable with p paid rounds.
        M = max(k, h)
        def legal(p, prev):
            if p >= m-1:
                return True
            if n % m == 0:
                return False
            return any(prev >= min(M, (n-1-t)//m*m)
                       for t in range(1, p+2))
        dp = {p: min((v+p for prev,v in dp.items() if legal(p, prev)),
                     default=10**9) for p in range(n+1)}
    print(n, *bounds(n), min(dp.values()))
    assert bounds(n)[1] <= min(dp.values()) <= bounds(n)[2]


def bounds(n):
    B = n*n//4-n+1
    w = [max(0, 3*min(k,n-k)-n) for k in range(n+1)]
    return (B+1)//2, max((B+1)//2, B-sum(w)//2), B


def counts(n):
    # Independent path DP using just adjacent total and deficit rules.
    # A deficit at k forces its predecessor to be nondeficient.
    B = 0
    a = b = 0
    for k in range(2,n-1):
        m = min(k,n-k)
        M = n-m
        loss = (m-1)+(min(k+1,n-k-1)-1)-(M-1)
        a,b = b,max(b,a+loss)
        B += m-1
    assert B-b >= bounds(n)[1], n


if __name__ == '__main__':
    print('n half new upper path')
    for n in range(3, 17):
        verify(n)
    for n in range(3, 1001):
        counts(n)
