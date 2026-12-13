"""Exact checks for prime-anchor.md. Python 3.10+ with assertions."""
from collections import deque
from itertools import combinations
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



def phi(x):
    return sum(gcd(i, x) == 1 for i in range(x))


def budget(p, q, a, detected):
    n = p**a*q
    assert p in detected
    inactive = [d for d in range(2, n+1) if n % d == 0 and d not in detected]
    ranks = {d: phi(d) for d in inactive}
    B = max([ranks[d] for d in inactive if d % p == 0] + [0])
    U = 0
    for r in (1, 2):
        for ds in combinations(inactive, r):
            if r == 2 and ds[1] % ds[0] == 0:
                continue
            L = sum(ds) - (gcd(*ds) if r == 2 else 0)
            U = max(U, L-1-sum(ranks[d] for d in ds))
    assert U <= (p-1)*B
    bound = (n-1)**2 - (n-n//p-1)*B + (n//p-1)*U
    assert bound <= (n-1)**2
    return B, U, bound


def weights(p, i, q):
    # q=1 checks the pure power case.
    u = p**i
    d = u*q
    step = u//p
    w = [0]*(u+(q-1)*step)
    for j in range(q):
        for x in range(u if q > 1 else step):
            w[j*step+x] += 1
    if q == 1:
        w = w[:step]
    assert min(w) > 0 and len(w) == d-phi(d)
    for b in range(2, d):
        if d % b == 0:
            assert len({sum(w[x::b]) for x in range(b)}) == 1


def example(q):
    n = 9*q
    h = [[1, -1, 0][i % 3] for i in range(n)]
    for i, delta in [(2, 1), (2+3*q, -1), (11, -1), (11+3*q, 1)]:
        h[i] += delta
    detected = {d for d in range(1, n+1) if n % d == 0 and active(h, d)}
    assert detected == {3, n}
    B, U, bound = budget(3, q, 2, detected)
    print(n, B, U, bound)
    if q != 2:
        return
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

    assert threshold <= bound
    maxima = [0, 0]
    total = 0
    for k in range(1, n):
        dist = distances(S for S in range(1, full+1) if S.bit_count() > k)
        group = int(k % 3 == 0)
        for S in range(1, full):
            if S.bit_count() == k:
                assert dist[S] <= (n-B, n+U)[group]
                maxima[group] = max(maxima[group], dist[S])
                total += 1
    assert total == full-1
    print('threshold', threshold, 'targets', total, 'maxima', maxima)



if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    count = 0
    for p in (3, 5, 7):
        for q in (2, 3, 5, 7, 11, 17):
            if q == p:
                continue
            for a in (1, 2, 3):
                weights(p, a, q)
                weights(p, a, 1)
                n = p**a*q
                rest = [d for d in range(2, n+1) if n % d == 0 and d != p]
                for mask in range(1 << len(rest)):
                    budget(p, q, a, {p} | {d for j, d in enumerate(rest) if mask >> j & 1})
                    count += 1
    print('spectral patterns', count)
    example(5)
    example(2)

