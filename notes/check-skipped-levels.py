"""Exact checks for skipped-levels.md. Python 3.10+ with assertions."""
from itertools import combinations


def avoids(S, p, B, i):
    # Use primitive-order energies to check the original Fourier condition.

    E = {}
    for d in range(1,p**i*B+1):
        if (p**i*B)%d == 0:
            E[d] = d*sum(sum(S[j::d])**2 for j in range(d))-sum(
                x for t,x in E.items() if d%t == 0)
    return not any(x for d,x in E.items() if d%p**i == 0 and d!=p**i)


def possible(k,A,B):
    return k >= B*((k*pow(B,-1,A))%A)


def witness(p,a,B,I,k):
    A = p**len(I)
    u = (k*pow(B,-1,A))%A
    v = (k-u*B)//A
    def digits(z, indices):
        return sum((z//p**(i-1)%p)*p**j for j,i in enumerate(indices))
    outside = sorted(set(range(1,a+1))-set(I))
    S = []
    for z in range(p**a*B):
        c = digits(z,outside)
        if u and c==0:
            bit = digits(z,I)<u
        else:
            bit = (c-int(u>0))*B+z%B < v
        S.append(int(bit))
    return S


def test(p,a,B,exhaust=False):
    n = p**a*B
    checked = 0
    for r in range(1,a+1):
        for I in combinations(range(1,a+1),r):
            A = p**r
            sizes = {k for k in range(n+1)
                     if possible(k,A,B) and possible(n-k,A,B)}
            assert n+1-len(sizes) == (A-1)*(B-1)
            for k in sizes:
                S = witness(p,a,B,I,k)
                assert sum(S)==k and all(avoids(S,p,B,i) for i in I)
                checked += 1
            if exhaust:
                actual = set()
                for mask in range(1<<n):
                    S = [(mask>>j)&1 for j in range(n)]
                    if all(avoids(S,p,B,i) for i in I):
                        actual.add(mask.bit_count())
                assert actual == sizes
    return checked


def budget(p,a,B,I):
    n = p**a*B
    m = p**max(I)*B
    F = (p**len(I)-1)*(B-1)
    R = (B-1)*sum((p-1)*p**(i-1) for i in I)
    return (F-1)*(n-m+1)-(n-F-1)*(m-R-2)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    # The checked degree-135 layers in check-transfer-layers.py.
    bills = []
    for s,div in [(1,1),(2,5),(3,15)]:
        bills.append(sum(k%div==0 and possible(k,3**s,5)
                         and possible(135-k,3**s,5) for k in range(2,135)))
    cost = 1+133*14+sum(x*y for x,y in zip(bills,(28,78,20)))
    print('degree 135', bills, cost)
    assert cost == 7579
    total = sum(test(*args) for args in [(2,2,3,True),(3,1,4,True),
                (2,3,3),(3,3,5),(3,4,4),(5,3,3),(3,4,7)])
    print('witnesses',total)
    for p,a,B,I in [(3,6,29,(1,3)),(3,7,29,(1,3)),(3,5,11,(1,3,4))]:
        print(p,a,B,I,'slack',budget(p,a,B,I))

