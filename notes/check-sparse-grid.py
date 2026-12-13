"""Exact tests for sparse-grid.md. Python 3.10+."""
from itertools import product,combinations_with_replacement


def fold(h,d):
    return [sum(h[i::d]) for i in range(d)]

def orders(h):
    E={}
    for d in range(1,len(h)+1):
        if len(h)%d==0:
            E[d]=d*sum(x*x for x in fold(h,d))-sum(v for j,v in E.items() if d%j==0)
            assert E[d]>=0
    return {d for d in E if E[d]}

def rectangles():
    count=0
    for p,q in [(3,5),(3,7),(5,7),(5,11)]:
        for x in combinations_with_replacement(range(5),p):
            for z in combinations_with_replacement(range(5),q):
                if q*sum(x)<p*sum(z) or x[0]==x[-1]==z[0]==z[-1]: continue
                count+=1
                a,b=max(((sum(t>r for t in x),sum(t<=r for t in z)) for r in range(5)),
                        key=lambda v:q*v[0]+p*v[1])
                assert q*a+p*b>p*q and a*b>=p
    print('nonnegative nonzero blocks',count)

def family(p,q,a,b):
    n=p**a*q**b
    K=(n//(p*q))*(p-1)*(q-1)
    # Starts j of e_(j+1)-e_j. Reflections have offsets 0 and 1.
    S={0}
    for k in range(1,K+1):
        assert S=={j%n for j in range(-(k//2),(k-1)//2+1)}
        S=S|{(-i-1)%n for i in S}|{(-i)%n for i in S}
    h=[-1,1]+[0]*(n-2)
    assert {p,q,n}<=orders(h)
    g=[0]*n
    for i in range(p):
        g[i*(n//p)]=1
        g[1+i*(n//p)]=-1
    assert n not in orders(g) and q in orders(g)
    # Collapse onto p-1 points, with one large fibre possible.
    f=list(range(p-1))+[i%(p-1) for i in range(n-p+1)]
    h=[-1]*n
    for y in f:h[y]+=1
    assert sum(z>0 for z in h)==p-1 and n in orders(h)
    active=orders(h)
    for d in range(2,n+1):
        if n%d==0 and d not in active:
            assert not any(fold(h,d))

def masks():
    n=15
    # Two positive sites, possibly very unequal positive coefficients.
    h=[0]*n
    for i in range(2,n):h[i]=-1
    h[0],h[1]=10,3
    assert n in orders(h)
    count=0
    for d in (3,5,15):
        a=fold(h,d)
        for bits in product((0,1),repeat=d):
            if not any(sum(a[i]*bits[(i+j)%d] for i in range(d)) for j in range(d)):
                assert not (orders(list(bits)) & orders(a))
            count+=1
    print('correlation tests',count)

def kernels():
    for d in (6,15,30,45,105,225,385,1155):
        primes=[p for p in (2,3,5,7,11) if d%p==0]
        C=[1]*d
        # Each CRT prime-power coordinate has a one-digit contrast.
        for p in primes:
            P=p
            while d%(P*p)==0:P*=p
            for i in range(d):
                C[i]*=p-1 if i%P==0 else -1 if i%(P//p)==0 else 0
        assert orders(C)=={d}
        for j in range(1,min(primes)):
            # Bounds valid for every j-point support, by extremal entries.
            assert C[0]+sum(sorted(C[1:])[:j-1])>sum(sorted(C[1:],reverse=True)[:j])
    for p,q,r in [(3,5,7),(5,7,11)]:
        n=p*q*r
        for j in range(1,min(p,4)):
            v=[0]*n
            for i in range(j):v[i]=2
            for i in range(j,3*j):v[i]=-1
            assert n in orders(v)
            assert any(d in orders(v) for d in (p,q,r,p*q,p*r,q*r))
    print('kernel checks passed')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    assert orders([1,1,-1,1,-1,-1]+[0]*9)=={3,5,15}
    kernels()
    rectangles()
    for p,q in [(3,5),(3,7),(5,7),(5,11),(7,11)]:
        for a,b in [(1,1),(2,1),(1,2),(2,2)]:
            family(p,q,a,b)
    masks()
    print('20 family parameters passed')

