"""Checks for word-growth.md with Python 3.10+, standard library only."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm


def phi(d):
    return sum(gcd(i,d) == 1 for i in range(d))


def rank(rows):
    # A lower bound on rational rank from a prime field.
    pivots = {}
    for row in rows:
        v = [x % 101 for x in row]
        for i in range(len(v)):
            x = v[i]
            if not x:
                continue
            if i not in pivots:
                pivots[i] = [y*pow(x,-1,101) % 101 for y in v]
                break
            v = [(y-x*z) % 101 for y,z in zip(v,pivots[i])]
    return len(pivots)


def letter(n,d):
    h = [1]+[0]*(d-1)
    for p in (2,3):
        if d % p == 0:
            h = [x-h[(i-d//p) % d] for i,x in enumerate(h)]
    return [i for i in range(n) for _ in range(1+h[i%d])]


def placements(n):
    u = list(range(n))
    A = [(-i) % n for i in u]
    B = [(1-i) % n for i in u]
    out = [u]
    x,y = u,u
    for j in range(1,phi(n)//3):
        x,y = [A[i] for i in y], [B[i] for i in x]
        out.extend([x,y])
    return out


def check_rank(n):
    t = phi(n)//3
    columns = []
    for d in (n,n//3):
        f = letter(n,d)
        for g in placements(n):
            h = [-1]*n
            for i in f:
                h[g[i]] += 1
            columns.append(h)
    r = rank(columns)
    assert r >= 2*t
    print('n, t, witnessed rank',n,t,r)


def antichains(p,q,a,b):
    n = p**a*q**b
    t = (n//(p*q)*(p-1)*(q-1))//q
    count = 0
    for r in range(1,min(a,b)+2):
        for ii in combinations(range(a+1),r):
            for jj in combinations(range(b+1),r):
                coords = list(zip(ii,reversed(jj)))
                if any(i+j < 2 for i,j in coords):
                    continue
                ds = [p**i*q**j for i,j in coords]
                ph = [d//(p if i else 1)//(q if j else 1)*
                      (p-1 if i else 1)*(q-1 if j else 1)
                      for (i,j),d in zip(coords,ds)]
                A,B,M = [max([0]+[v for d,v in zip(ds,ph) if d%z == 0])
                         for z in (p,q,p*q)]
                R = (p*q-1)*M+(p-1)*(A-M)+(q-1)*(B-M)
                L = sum(ds)-sum(gcd(x,y) for x,y in zip(ds,ds[1:]))
                assert L-1-sum(ph) <= R+t
                if L-1-sum(ph)>R:
                    assert L+2*t <= n
                count += 1
    return count


def gap():
    ds = [2**(2+8*i)*3**(2+5*(5-i)) for i in range(6)]
    n = lcm(*ds)
    U0 = sum(ds)-sum(gcd(x,y) for x,y in zip(ds,ds[1:]))-1-sum(d//3 for d in ds)
    R = 5*max(ds)//3
    assert U0 > R
    assert U0-R <= n//9
    print('six orders, excess over old reserve',U0-R)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    for n in (18,36,54,72,108):
        check_rank(n)
    for p,q in [(2,3),(2,5),(3,5),(5,7)]:
        f = F(1,4*p*q)+F(1,q*q)
        for r in range(3,51):
            assert f == F(1,4*p**(r-2)*q)+sum(F(1,p**(r-i)*q**(i-1)) for i in range(3,r+1))
            assert 2*f <= F(1,q)
            f = f/p+F(1,q**r)
    print('antichains',sum(antichains(p,q,8,8)
          for p,q in [(2,3),(2,5),(3,5),(5,7)]))
    gap()

