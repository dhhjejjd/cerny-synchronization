"""Exact checks for folded-budget.md. Python 3.10+, standard library."""
from collections import deque
from math import gcd


def rank(rows):
    # Fraction-free elimination over Q.
    basis = {}
    for v in rows:
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in basis:
                basis[i] = v
                break
            w = basis[i]
            v = [w[i]*x - v[i]*y for x, y in zip(v, w)]
            g = gcd(*v)
            if g:
                v = [x//g for x in v]
    return len(basis)


def check(m):
    n = 2*m
    h = [(-1)**i for i in range(m)] + [0]*m
    h[1], h[m+1] = 0, -1
    assert [h[i]+h[i+m] for i in range(m)] == [(-1)**i for i in range(m)]
    assert rank([h[i:]+h[:i] for i in range(n)]) == m+1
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
    budget = 1 + (n-2)*n - (n//2-1)*(m-2) + (m//2-1)*(m-2)
    assert threshold <= budget <= (n-1)**2
    counts = [0, 0, 0]
    maxima = [0, 0, 0]
    for k in range(1, n):
        dist = distances(S for S in range(1, full+1) if S.bit_count() > k)
        group = 0 if k % 2 else (2 if k % 4 == 0 else 1)
        for S in range(1, full):
            if S.bit_count() == k:
                assert dist[S] <= (n-m+2, n, n+m-2)[group]
                counts[group] += 1
                maxima[group] = max(maxima[group], dist[S])
    assert sum(counts) == full-1
    print(n, 'threshold', threshold, 'budget', budget, 'targets', sum(counts),
          'maxima', maxima)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    for m in range(4, 501):
        for D in range(2, m+1):
            if m % D:
                continue
            for q in (2, 3, 4, 5, 7):
                n = q*m
                assert (n-n//D-1)*(m-m//2) >= (m//D-1)*(m-2)
    for m in (4, 6, 8):
        check(m)
