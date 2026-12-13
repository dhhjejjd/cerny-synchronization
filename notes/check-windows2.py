"""Finite checks for the adjacent-phase bound. Python 3.10+."""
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
                s = t+m
                r = abs(h-k) % k
                if r:
                    assert s+r < n
                    assert costs[hole(s, r)] >= m
                    join(s, s+r)
                assert group[t] == group[t+k]
                assert (r == 0) == (n % k == 0)
        dp = {p: min((v+p for prev,v in dp.items()
                      if p >= m-1 or (n % k and prev >= m)), default=10**9)
              for p in range(n+1)}
    lower = min(dp.values())
    upper = n*n//4-n+1
    assert upper <= 2*lower <= 2*upper
    print(n, lower, upper)


if __name__ == '__main__':
    for n in range(3, 16):
        verify(n)
