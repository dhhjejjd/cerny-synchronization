"""Checks for paired-orders.md. Python 3.10+, standard library."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd


def phi(x):
    return sum(gcd(x, i) == 1 for i in range(x))


def active(h):
    n = len(h)
    # Sum of squared evaluations on primitive roots by divisor inversion.
    energy = {}
    for d in range(1, n+1):
        if n % d == 0:
            energy[d] = d*sum(sum(h[i::d])**2 for i in range(d)) - sum(
                v for t, v in energy.items() if d % t == 0)
            assert energy[d] >= 0
    return {d for d, v in energy.items() if v}


def staircase(ds):
    weights = [1]*ds[0]
    for x, y in zip(ds, ds[1:]):
        c = gcd(x, y)
        out = [0]*(len(weights)+y-c)
        for i in range(0, y, c):
            for j, w in enumerate(weights):
                out[i+j] += w
        weights = out
    return weights


def check(p, q, a, b):
    n = p**a*q**b
    grid = {(i,j): p**i*q**j for i in range(a+1) for j in range(b+1) if i+j >= 2}
    tot = {d: phi(d) for d in grid.values()}
    for (i,j), d in grid.items():
        parents = ([d//p] if i else []) + ([d//q] if j else [])
        w = staircase(parents)
        assert len(w) == d-tot[d] and min(w) > 0
        for t in parents:
            assert len({sum(w[x::t]) for x in range(t)}) == 1
    count = worst = 0
    for r in range(1, min(a,b)+2):
        for ii in combinations(range(a+1), r):
            for jj in combinations(range(b+1), r):
                coords = list(zip(ii, reversed(jj)))
                if not all(c in grid for c in coords):
                    continue
                ds = [grid[c] for c in coords]
                L = sum(ds)-sum(gcd(x,y) for x,y in zip(ds,ds[1:]))
                if n <= 500:
                    w = staircase(ds)
                    assert len(w) == L and min(w) > 0
                    for d in ds:
                        assert len({sum(w[x::d]) for x in range(d)}) == 1
                U = L-1-sum(tot[d] for d in ds)
                M = max([0]+[tot[d] for d in ds if d % (p*q) == 0])
                A = max([M]+[tot[d] for d in ds if d % p == 0])
                B = max([M]+[tot[d] for d in ds if d % q == 0])
                reserve = (p*q-1)*M+(p-1)*(A-M)+(q-1)*(B-M)
                assert U <= reserve
                worst = max(worst, U)
                count += 1
    return count, worst


def example():
    n = 36
    for offset, base in [(0, [1,-1]), (2, [1,-1,0])]:
        h = base*(n//len(base))
        for i, w in [(0,1), (12,-1), (18,-1), (30,1)]:
            h[offset+i] += w
        assert min(h) >= -1 and sum(h) == 0
        assert active(h) == {len(base), n}
    print('degree 36, orders 2,3,36 active')
    # Remove the active mixed top when computing the exact expense.
    ds = [4, 6, 9, 12, 18]
    U = max(len(staircase(list(J)))-1-sum(phi(d) for d in J)
            for r in range(1, 4) for J in combinations(ds, r)
            if all(y % x for x,y in combinations(J,2)))
    print('expense', U, 'budget', 35**2-29*6+5*U)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    count = 0
    for p,q in [(2,3),(2,5),(2,7),(3,5),(3,7),(5,7)]:
        T = F((p*q-1)*(p-1)*(q-1)-(p+q-2), p+q-1)
        print(p,q,'width',T,'p exponent',int(T)+int((1-F(p,q))*T))
        for a in range(1, 5):
            for b in range(1, 5):
                if p**a*q**b > 30000:
                    continue
                if min(a,b) <= T or a <= int(T)+int((1-F(p,q))*T) or ((p,q)==(2,3) and (a<=3 or b<=2)):
                    count += check(p,q,a,b)[0]
    print('antichains', count)
    example()

