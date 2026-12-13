"""Finite checks of the slow clique bound. Python 3.10+, standard library."""
from itertools import combinations, product
from collections import deque
from math import comb, prod


def compression(Q, letters, k):
    # Reverse BFS to the first loss of size, with all k-sets as starts.
    rev = {S: [] for S in combinations(Q, k)}
    dist = {}
    for S in rev:
        for a in letters:
            T = tuple(sorted({a[x] for x in S}))
            if len(T) < k:
                dist[S] = 1
            else:
                rev[T].append(S)
    todo = deque(dist)
    while todo:
        T = todo.popleft()
        for S in rev[T]:
            if S not in dist:
                dist[S] = dist[T] + 1
                todo.append(S)
    return dist


def clique_rank(Q, k, slow, p=101):
    # Nonzero minors on each support since all state labels differ mod p.
    assert len(Q) < p
    edges = sorted(slow)
    basis = {}
    for S in combinations(Q, k):
        if not slow.issuperset(combinations(S, 2)):
            continue
        row = [0]*len(edges)
        for i, j in combinations(range(k), 2):
            rest = [x for x in S if x not in (S[i], S[j])]
            v = prod(y-x for x, y in combinations(rest, 2))
            row[edges.index((S[i], S[j]))] = (-1)**(i+j+1)*v % p
        for i in range(len(row)):
            x = row[i]
            if not x:
                continue
            if i not in basis:
                basis[i] = [y*pow(x, -1, p) % p for y in row]
                break
            row = [(y-x*z) % p for y, z in zip(row, basis[i])]
    return len(basis)


def verify(Q, letters):
    d = compression(Q, letters, 2)
    if len(d) < comb(len(Q), 2):
        return False
    for k in range(2, len(Q)+1):
        times = compression(Q, letters, k)
        assert len(times) == comb(len(Q), k)
        for h in range(max(times.values())+1):
            slow = {e for e in d if d[e] > h}
            r = clique_rank(Q, k, slow)
            assert max(times.values()) <= h+r
            assert r <= comb(len(Q)-k+2, 2)
    return True


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    Q = range(4)
    count = sum(verify(Q, A) for A in combinations(product(Q, repeat=4), 2))
    assert count == 25728
    print('synchronizing binary inputs:', count)
    for a, b in [(3, 3), (4, 5), (6, 6)]:
        Q = range(a+b)
        slow = {(x, y) for x in range(a) for y in range(a, a+b)} | {(0, 1)}
        letters = [tuple((i+1) % len(Q) for i in Q), (1, 0, *Q[2:])]
        for x, y in set(combinations(Q, 2))-slow:
            letters.append(tuple(x if i == y else i for i in Q))
        d = compression(Q, letters, 2)
        assert {e for e in d if d[e] > 1} == slow
        r = clique_rank(Q, 3, slow)
        t = max(compression(Q, letters, 3).values())
        assert r == b and t <= 1+r
        print((a, b), 'triple maximum', t, 'bound', 1+r,
              'cycle bound', 1+len(slow)-len(Q)+1)

