"""Exact arithmetic and small direct checks for sector-obstruction.md."""
from math import gcd, lcm


def parameters(t):
    L = 1
    while L <= 6*t:
        L *= 3
    buckets = [[] for _ in range(8)]
    D = 2**(8*t+7)*L*3**5
    for i in range(8*t):
        x = 2**(8+i)
        y = L*3**5
        while x*y < D:
            y *= 3
        assert D <= x*y < 3*D
        buckets[4*(x*y-D)//D].append((x,y))
    pairs = max(buckets, key=len)[:t]
    assert len(pairs) == t
    ds = [x*y for x,y in pairs]
    assert 4*max(ds) < 5*min(ds)
    assert all(a % b and b % a for a in ds for b in ds if a != b)
    K = sum((x//2+1)*(L+2*y//3) for x,y in pairs)
    assert 48*K <= 17*sum(ds)
    M = max(ds)//3
    assert 80*(t*min(ds)//2-K) > 11*t*M
    print('branches', t, 'ambient bits', lcm(*ds).bit_length(),
          'gap exceeds 5M', t*min(ds)//2-K > 5*M)


def energy(mask):
    n = len(mask)
    E = {}
    for d in range(1,n+1):
        if n % d == 0:
            E[d] = d*sum(sum(mask[i::d])**2 for i in range(d)) - sum(
                v for k,v in E.items() if d % k == 0)
            assert E[d] >= 0
    return {d for d,v in E.items() if v}


def small():
    # Smaller exponents test the mask identities, not the asymptotic gap.
    L = 27
    pairs = [(4,243),(8,81)]
    n = lcm(*(x*y for x,y in pairs))
    mask = [0]*n
    for z in range(n):
        for i,(x,y) in enumerate(pairs):
            for sign in (1,-1):
                w = sign*z
                if w % L in range(3*i+1,3*i+4) and w % x < x//2 and w % y < y//3:
                    mask[z] += 1
    assert max(mask) == 1 and all(mask[z] == mask[-z] for z in range(n))
    assert sum(mask)*L == n*len(pairs)
    support = energy(mask)
    assert not {2,3} & support
    assert all(x*y in support for x,y in pairs)
    assert all(any(x*y % d == 0 for x,y in pairs) for d in support)
    for d in range(2,n+1):
        if n % d or d in support:
            continue
        h = [0]*d
        h[0] = 1
        for p in (2,3):
            if d % p == 0:
                h = [a-h[(i-d//p) % d] for i,a in enumerate(h)]
        assert min(h) >= -1 and sum(h) == 0 and energy(h*(n//d)) == {d}
    print('small degree', n, 'support', sorted(support))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    small()
    for t in (1, 5, 40, 100):
        parameters(t)
