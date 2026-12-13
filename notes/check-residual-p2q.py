"""Checks for the residual p^2 q spectrum. Standard library, Python 3.10+."""
from itertools import product


def budget(p, q):
    m = p*q
    n = p*m
    F = (p-1)*(q-1)
    def representable(k):
        return k >= q*((k*pow(q,-1,p)) % p)
    cheap = {k for k in range(1,n)
             if not representable(k) or not representable(n-k)}
    assert len(cheap) == F and 1 in cheap
    assert not any(k%p == 0 or k%q == 0 for k in cheap)
    C = ((F-1)*(n-m)-(p*p-1)*(p-1))//(n-F-1)
    assert C >= 2
    assert (n-n//p-1)*p*F >= (n//p-1)*(n-2)
    return C,cheap


def active(f):
    n = len(f)
    h = [-1]*n
    for y in f:
        h[y] += 1
    E = {}
    for d in range(1,n+1):
        if n % d == 0:
            E[d] = d*sum(sum(h[i::d])**2 for i in range(d)) - sum(
                v for j,v in E.items() if d % j == 0)
            assert E[d] >= 0
    return {d for d,v in E.items() if v}


def example(p,q):
    C,cheap = budget(p,q)
    m,n = p*q,p*p*q
    I = list(range(n))
    f = [x-p if x%m == p else x+p if x%m == q else x for x in I]
    swap = I.copy()
    swap[1],swap[2] = 2,1
    alphabet = [[-x%n for x in I],[(1-x)%n for x in I],f,swap]
    def word(w):
        image = I
        for j in w:
            image = [alphabet[j][x] for x in image]
        return image
    assert set().union(*(active(a) for a in alphabet)) == {m}
    assert all(n not in active(word(w)) for w in product(range(4),repeat=2))
    assert n in active(word((2,1,3)))
    if n==45:
        print('degree 45 cheap sizes',sorted(cheap),'overhead limit',C)
    return C


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    primes = (3,5,7,11,13,17,19)
    print('budget pairs',sum(budget(p,q)[0]>=2 for p,q in product(primes,repeat=2) if p!=q))
    print('first activation at three',sum(example(p,q)>=2
          for p,q in product(primes[:4],repeat=2) if p!=q))

