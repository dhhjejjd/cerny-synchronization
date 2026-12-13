"""Check the binary rotation obstruction. Run with Python 3.10+ without -O."""
from collections import deque
from math import lcm


def automaton(d):
    assert d[0] == 1 and all(x >= 2 for x in d[1:]) and len(d) >= 2
    P = lcm(*d)
    H = P + 1
    X = [(i, x) for i, m in enumerate(d) for x in range(m)]
    N = len(X)
    idx = {z: j for j, z in enumerate(X)}
    b, c = [], []
    for t in range(H):
        for i, x in X:
            b.append(idx[((i+1) % len(d), 0)] if t else idx[(i, (x+1) % d[i])])
            if t < H-1:
                c.append((t+1)*N + idx[i, x])
            else:
                c.append(t*N + idx[(0 if x == d[i]-1 else 1, 0)])
    return P, X, {'b': b, 'c': c}


def connected(A):
    edges = list(zip(*A.values()))
    rev = [[] for _ in edges]
    for u, row in enumerate(edges):
        for v in row:
            rev[v].append(u)
    for graph in (edges, rev):
        seen = {0}
        todo = [0]
        while todo:
            for v in graph[todo.pop()]:
                if v not in seen:
                    seen.add(v)
                    todo.append(v)
        assert len(seen) == len(edges)


def shortest(A):
    # Count words, including ties leading to the same subset.
    Q = tuple(range(len(A['b'])))
    seen = {Q}
    layer = {Q: 1}
    depth = 0
    while layer:
        count = sum(v for S, v in layer.items() if len(S) == 1)
        if count:
            return depth, count
        nxt = {}
        for S, v in layer.items():
            for a in A.values():
                T = tuple(sorted({a[q] for q in S}))
                if T not in seen:
                    nxt[T] = nxt.get(T, 0) + v
        seen.update(nxt)
        layer = nxt
        depth += 1
    raise ValueError("no reset word")


def check(d):
    P, X, A = automaton(d)
    N = len(X)
    n = len(A['b'])
    connected(A)
    w = 'c' + 'b'*P + 'c'*(P+1)
    assert shortest(A) == (len(w), 1)
    S = set(range(n))
    for h, a in enumerate(w, 1):
        S = {A[a][q] for q in S}
        if 2 <= h <= P:
            assert S == {q for q, (i, x) in enumerate(X) if x == (h-2) % d[i]}
    assert len(S) == 1
    T = list(range(n))
    for h in reversed(range(len(w))):
        T = [T[q] for q in A[w[h]]]
        if 2 <= h <= P:
            assert len(set(T)) == 2
            # Factor each suffix through the same partition into N b-fibres.
            assert len(set(zip(A['b'], T))) == N == len(set(A['b']))
    assert len(set(T)) == 1
    print(d, 'n', n, 'unique shortest length', len(w),
          'cuts', P-2, 'dimension upper bound', (N-1)**2)
    return P-2 > (N-1)**2


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    check((1, 2, 3))
    assert check((1, 3, 4, 5, 7))

