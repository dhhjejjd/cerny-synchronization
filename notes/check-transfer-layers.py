"""Finite checks for transfer-layers.md, Python 3.10+ without -O."""
from math import gcd


def phi(d):
    return sum(gcd(i,d) == 1 for i in range(d))


def orders(v):
    # Exact squared Fourier norms on primitive orbits by divisor inversion.
    E = {}
    n = len(v)
    for d in range(1,n+1):
        if n%d == 0:
            E[d] = d*sum(sum(v[i::d])**2 for i in range(d)) - sum(
                x for j,x in E.items() if d%j == 0)
            assert E[d] >= 0
    return {d for d,x in E.items() if x}


def push(v,f):
    w = [0]*len(f)
    for i,x in enumerate(v):
        w[f[i]] += x
    return w


def example(a):
    n = 3**a * 5
    Q = list(range(n))
    letters = [[-x%n for x in Q],[(1-x)%n for x in Q],
               [x-3 if x%15==3 else x+3 if x%15==5 else x for x in Q]]
    # Exchange adjacent ternary digits modulo 3**a while fixing mod 5.
    for i in range(a-1):
        u = 3**i
        c = 5*pow(5,-1,3**a)
        perm = [(x-2*c*u*(x//(u*3)%3-x//u%3))%n for x in Q]
        assert sorted(perm) == Q
        letters.append(perm)
    merged = {(x,x) for x in Q}
    while True:
        new = {(x,y) for x in Q for y in Q
               if any((f[x],f[y]) in merged for f in letters)}-merged
        if not new:
            break
        merged |= new
    assert len(merged) == n*n
    layer = set().union(*(orders([z-1 for z in push([1]*n,f)]) for f in letters))
    assert layer == {15}
    seen, layers = set(), []
    while layer:
        layers.append(sorted(layer))
        seen |= layer
        new = set()
        for d in layer:
            v = [int(i%d==0) for i in Q]
            for p in (3,5):
                if d%p == 0:
                    v = [x-v[(i-d//p)%n] for i,x in enumerate(v)]
            assert orders(v) == {d}
            # The shifts span the whole primitive space.
            for f in letters:
                for i in range(d):
                    new |= orders(push(v[i:]+v[:i],f))
        layer = new-seen
    assert sum(phi(d) for d in seen) == n-1
    assert len(layers) >= 3
    print(n,layers,[sum(map(phi,row)) for row in layers])


def budgets():
    count = 0
    for A in range(3,102,2):
        for B in range(A+2,102,2):
            if gcd(A,B)>1:
                continue
            m,F = A*B,(A-1)*(B-1)
            gaps = [k for k in range(1,m) if k < A*((k*pow(A,-1,B))%B)]
            assert len(gaps)*2 == F and 1 in gaps
            for r in (2,3,4,7,13,100):
                n = r*m
                assert (F-1)*(n-m) >= (n-F-1)*(A+B-3)
                count += 1
    print('budget triples',count)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    budgets()
    example(2)
    example(3)
