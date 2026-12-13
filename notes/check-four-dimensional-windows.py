"""Finite proof for four-dimensional-windows.md, Python 3.10+, assertions on."""
from collections import Counter
from functools import cache
from itertools import product, permutations

BITS = list(product((0,1), repeat=4))
PIVOTS = [tuple(int(i==j) for j in range(5)) for i in range(5)]


def evaluate(row,bits):
    return sum(a*b for a,b in zip(row[1:],bits))


def patterns():
    candidates = sorted(set(permutations((1,1,-1,0,0))) |
                        set(permutations((1,1,1,-1,-1))))
    assert len(candidates)==40
    masks = [sum(1<<i for i,b in enumerate(BITS) if evaluate(row,b) in (0,1))
             for row in candidates]
    pool = {(1<<16)-1}
    for mask in masks:
        pool.update([s&mask for s in pool if (s&mask).bit_count()>=10])
    for s in sorted(pool):
        rows = PIVOTS+[row for row,m in zip(candidates,masks) if s&m==s]
        cols = []
        for i,b in enumerate(BITS):
            values = [evaluate(row,b) for row in rows]
            assert (set(values)<={0,1})==bool(s>>i&1)
            if i and s>>i&1:
                cols.append(sum(z<<j for j,z in enumerate(values)))
        yield len(rows),tuple(cols)


def schedules(n,cols):
    full = (1<<n)-1
    triples = [(a,b,c) for a,b,c in permutations(cols,3)
               if a^b==c and (not a&b or not b&c or not a&c)]

    @cache
    def allowed(later,a):
        # A whole side of a must meet both sides of every later cut.
        return any(all(side&b and side&(full^b) for b in cols if later>>b&1)
                   for side in (a,full^a))

    @cache
    def prepend(used,first):
        result = {(0,0)}
        for a,b,c in triples:
            if used>>a&1 or used>>b&1:
                continue
            overlap = c==first
            if not overlap and (used>>c&1 or not allowed(used,c)):
                continue
            tail = used | (1<<c)
            if not allowed(tail,b) or not allowed(tail|(1<<b),a):
                continue
            enlarged = tail | (1<<a) | (1<<b)
            result.update((d+1,e+int(overlap)) for d,e in prepend(enlarged,a))
        return result
    return prepend(0,0)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    table = Counter()
    for n,cols in patterns():
        pairs = schedules(n,cols)
        peak = max(d for d,e in pairs)
        table[n,len(cols),peak] += 1
        assert peak<=4
        if peak==4:
            assert n==5 and {e for d,e in pairs if d==4}=={1}
    assert table=={(5,15,4):1,(6,11,3):30,(6,9,3):10,(7,9,2):30,(7,9,3):120}
    print(sorted(table.items()))
