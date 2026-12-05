"""Python 3.10+. Exact labelled counts; conjugate only the first map."""
from collections import Counter, deque
from itertools import permutations, product


def images(f):
    table = [0] * (1 << len(f))
    for s in range(1, len(table)):
        bit = s & -s
        table[s] = table[s ^ bit] | (1 << f[bit.bit_length() - 1])
    return table


def reverse(a, b, n):
    pred = [[] for _ in a]
    for s in range(1, len(a)):
        pred[a[s]].append(s)
        pred[b[s]].append(s)
    todo = deque(1 << i for i in range(n))
    dist = [-1] * len(a)
    for s in todo:
        dist[s] = 0
    while todo:
        s = todo.popleft()
        for t in pred[s]:
            if dist[t] < 0:
                dist[t] = dist[s] + 1
                todo.append(t)
    return dist


def forward(start, maps):
    # Independent set representation; returns an actual shortest word.
    todo = deque([(frozenset(start), '')])
    seen = {todo[0][0]}
    while todo:
        s, w = todo.popleft()
        if len(s) == 1:
            return w
        for letter, f in zip('ab', maps):
            t = frozenset(f[i] for i in s)
            if t not in seen:
                seen.add(t)
                todo.append((t, w + letter))


def certificate(f, g):
    maps = (f, g)
    return (forward(range(len(f)), maps),
            'a' + forward(f, maps), 'b' + forward(g, maps))


def classify(n):
    maps = list(product(range(n), repeat=n))
    tables = dict(zip(maps, map(images, maps)))
    perms = list(permutations(range(n)))
    covered = set()
    hist = Counter()
    total = critical = 0
    best = -1
    witness = None
    for f in maps:
        if f in covered:
            continue
        orbit = set()
        for p in perms:
            h = [0] * n
            for i in range(n):
                h[p[i]] = p[f[i]]
            orbit.add(tuple(h))
        covered.update(orbit)
        a = tables[f]
        for g, b in tables.items():
            d = reverse(a, b, n)
            length = d[-1]
            if length < 0:
                continue
            weight = len(orbit) * (1 + (f == g))
            total += weight
            critical += weight * (length == (n - 1)**2)
            ranks = (a[-1].bit_count(), b[-1].bit_count())
            forced = min(1 + d[t[-1]] for t, r in zip((a,b), ranks)
                         if r == min(ranks))
            assert forced in (length, length + 1)
            if forced > length:
                assert max(ranks) < n and ranks[0] != ranks[1]
                if min(ranks) <= 3:
                    assert forced <= (n - 1)**2
                hist[length] += weight
                if length > best:
                    best = length
                    witness = (f,g)
    assert len(covered) == n**n
    assert all(v % 2 == 0 for v in [total,critical,*hist.values()])
    print(n, 'sync',total//2,'critical',critical//2,
          'delta=1', {k:hist[k]//2 for k in sorted(hist)})
    if witness:
        words = certificate(*witness)
        assert len(words[0]) == best
        print('witness',witness,words)


if __name__ == '__main__':
    regression = certificate((1,0,0,0),(0,2,3,0))
    assert regression == ('bbb','abbb','bbb')
    for n in range(2,6):
        classify(n)
    six_words = certificate((4,1,2,1,0,0), (0,4,3,5,2,3))
    assert tuple(map(len, six_words)) == (18,19,18)
    print('six-state forward certificate', six_words)
    for m in range(3,10):
        a = tuple((i+1)%m for i in range(m)) + (2,2)
        b = (1,) + tuple(range(1,m)) + (m,m+1)
        w, aw, bw = certificate(a,b)
        assert (len(w),len(aw),len(bw)) == ((m-1)**2,(m-1)**2+1,(m-1)**2)
