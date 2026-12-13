"""Finite checks for directed-boundary.md. Python 3.10+, standard library."""
from itertools import product
from math import gcd


def size_check(n):
    # Fix the first endpoint to 0 by translating the target.
    # Test all relative positions of the reflection axis.
    full = (1<<n)-1
    def rot(S,r):
        return ((S>>r)|(S<<(n-r))) & full
    total = 0
    for r in range(1,n):
        if gcd(r,n)!=1:
            continue
        for axis in range(n):
            fail = [set() for _ in range(n)]
            for S in range(1,full):
                T = rot(S,r)
                U,V = T & ~S,S & ~T
                assert U and V
                diff = sum(i*(((V>>i)&1)-((U>>i)&1)) for i in range(n))
                assert (diff-r*S.bit_count())%n==0
                # Starts for forward edges at 0, and backward edges at axis.
                cost = min([2*min(i,n-i) for i in range(n) if U>>i&1] +
                           [1+2*min((axis-i)%n,(i-axis-1)%n)
                            for i in range(n) if V>>i&1])
                assert cost <= n-1
                for h in range(n-cost,n):
                    fail[h].add(S.bit_count())
            for h in range(1,n):
                cap = h+h*(h+1)*(2*h+1)//6
                if r in (1,n-1):
                    cap = min(cap,2*h)
                assert len(fail[h])<=cap
                total += 1
    return total


def example(k):
    n = 4*k+3
    lo = k-2
    Q = list(range(n))
    f = Q.copy()
    f[lo:lo+5] = [lo+i for i in (1,3,3,4,4)]
    assert len(set(f))==n-2
    assert [f[f[f[x]]] for x in range(lo,lo+5)] == [lo+4]*5
    # Verify the separator on all pure reflection suffixes.
    def dist(x):
        return min(x%n,(-x)%n)
    for i in range(-((k+1)//2),(k+1)//2+1):
        for sign in (1,-1):
            for x in range(lo,lo+4):
                assert dist(sign*f[x]+i)>dist(sign*x+i)
    if k<=8:
        A = [[-x%n for x in Q],[(1-x)%n for x in Q],f]
        for w in product(range(3),repeat=k+1):
            image = Q
            for a in w:
                image = [A[a][x] for x in image]
            assert (sum(map(dist,image))>sum(map(dist,Q))) == (2 in w)
    savings = sum(max(0,n-2-2*h) for h in range(1,n))
    assert savings==(n-3)**2//4 and savings>=2*(n-2)
    return (n-1)**2+2*(n-2)-savings


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    print('size bounds',sum(size_check(n) for n in range(3,12)))
    for k in range(6,101):
        upper = example(k)
        if k<=8:
            print(4*k+3,upper)

