"""Finite checks for transfer-p2q.md. Python 3.10+, standard library."""
from itertools import product



def arithmetic(p,q):
    m,P = p*q,p*p
    n,F = P*q,(p-1)*(q-1)
    cheap = (F-1)*(n-m+1)
    extra = (n-F-1)*(p+q-3)
    assert cheap >= extra
    G,D = n-m-P-q+3,P+m-p
    assert 2*G >= D-1
    for r in (p,q):
        assert (n-n//r-1)*G >= (n//r-1)*(D-1)
    if {p,q} == {3,5}:
        print(n, 'top budget slack',cheap-extra,'lower gain',G,'cost',D-1)


def support(v):
    # Exact energies on primitive orders via divisor inversion.
    E = {}
    for d in range(1,len(v)+1):
        if len(v)%d == 0:
            E[d] = d*sum(sum(v[i::d])**2 for i in range(d))-sum(
                x for t,x in E.items() if d%t == 0)
            assert E[d] >= 0
    return {d for d,x in E.items() if x}


def push(f,v):
    w = [0]*len(v)
    for i,y in enumerate(f):
        w[y] += v[i]
    return w


def check(p,q):
    m,n = p*q,p*p*q
    F = (p-1)*(q-1)
    f = [x-p if x%m==p else x+p if x%m==q else x for x in range(n)]
    h = [x-1 for x in push(f,[1]*n)]
    assert support(h)=={m}
    swap = list(range(n))
    swap[1],swap[2] = 2,1
    block = [x+1 if x%m==1 else x-1 if x%m==2 else x for x in range(n)]
    orbit = [h[i:]+h[:i] for i in range(F)]
    for a,top in [(swap,True),(block,False)]:
        out = [push(a,v) for v in orbit]
        orders = set().union(*(support(v) for v in out))
        assert (n in orders) == top and orders-{m}
        # The block permutation only tests the transfer lemma.
        # No synchronization assumption is made for this second test.
        for sign in (1,-1):
            L = n-F-1 if top else p*p+q-2
            # One representative per residue modulo m, or a q-class.
            v = ([int(x<m) for x in range(n)] if top
                 else [int(x%q==0) for x in range(n)])
            assert support(v) & orders and m not in support(v)
            rows = [[v[(sign*a[x]+j)%n] for x in range(n)] for j in range(n)]
            hits = [m in support(row) for row in rows]
            assert all(any((hits+hits)[i:i+L]) for i in range(n))
            row = rows[hits.index(True)]
            for b in (1,-1):
                gains = [sum(h[x]*row[(b*x+j)%n] for x in range(n)) for j in range(m)]
                assert sum(x>0 for x in gains)>=2


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    primes = [x for x in range(3,501,2) if all(x%j for j in range(2,x))]
    pairs = [(p,q) for p,q in product(primes,repeat=2) if p!=q]
    for p,q in pairs:
        arithmetic(p,q)
    print('arithmetic pairs',len(pairs))
    for p,q in ((3,5),(5,3),(3,7),(7,3)):
        check(p,q)
        print('transfer tests passed',p,q)

