"""Exact checks for two-period-budget.md. Python 3.10+, no dependencies."""
from collections import deque
from math import gcd


def active(h, d):
    # Sum of squared Fourier magnitudes over primitive d-th roots.
    # The Ramanujan sum is computed by subtracting smaller orders.
    sums = {}
    for b in range(1, d+1):
        if d % b == 0:
            sums[b] = [(b if j % b == 0 else 0)
                       - sum(v[j] for a, v in sums.items() if b % a == 0)
                       for j in range(d)]
    return sum(x*y*sums[d][(i-j) % d] for i, x in enumerate(h)
               for j, y in enumerate(h)) > 0


def check():
    n = 18
    h = [[1, -1, 0][i % 3] for i in range(n)]
    for i, delta in [(2, 1), (8, -1), (11, -1), (17, 1)]:
        h[i] += delta
    assert [d for d in range(1, n+1) if n % d == 0 and active(h, d)] == [3, 18]
    f = [i for i, delta in enumerate(h) for _ in range(1+delta)]
    letters = [[(-x) % n for x in range(n)], [(1-x) % n for x in range(n)],
               f, [1, 0, *range(2, n)]]
    # Inverse-image graph and transpose, generated independently of the budget.
    rev = [[] for _ in range(1 << n)]
    for a in letters:
        pre = [0]*n
        for x, y in enumerate(a):
            pre[y] |= 1 << x
        image = [0]*(1 << n)
        for S in range(1, 1 << n):
            bit = S & -S
            image[S] = image[S ^ bit] | pre[bit.bit_length()-1]
            rev[image[S]].append(S)

    def distances(starts):
        dist = dict.fromkeys(starts, 0)
        queue = deque(dist)
        while queue:
            S = queue.popleft()
            for T in rev[S]:
                if T not in dist:
                    dist[T] = dist[S]+1
                    queue.append(T)
        return dist

    full = (1 << n)-1
    reset = distances([full])
    threshold = min(reset.get(1 << x, 1 << n) for x in range(n))

    assert threshold <= 248
    maxima = [0, 0]
    total = 0
    for k in range(1, n):
        dist = distances(S for S in range(1, full+1) if S.bit_count() > k)
        group = int(k % 3 == 0)
        for S in range(1, full):
            if S.bit_count() == k:
                assert dist[S] <= (12, 23)[group]
                maxima[group] = max(maxima[group], dist[S])
                total += 1
    assert total == full-1
    print('threshold', threshold, 'targets', total, 'maxima', maxima)


def weights(d, e):
    g = gcd(d, e)
    w = [0]*(d+e-g)
    for i in range(d):
        for j in range(0, e, g):
            w[i+j] += 1
    assert min(w) > 0
    for t in (d, e):
        assert len({sum(w[i::t]) for i in range(t)}) == 1


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    for d in range(2, 51):
        for e in range(2, 51):
            weights(d, e)
    for p in (3, 5, 7, 11, 13, 17, 19):
        for a in range(2, 7):
            P = p**a
            for q in range(2, (p-1)**2+1):
                if q % p == 0:
                    continue
                n = P*q
                e = n//p
                assert (n-e-1)*(P-P//p) >= (e-1)**2
    check()
