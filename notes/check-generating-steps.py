"""Exact checks for generating-steps.md. Python 3.10+, standard library."""
from math import gcd


def exact(n):
    # Bit S denotes the subset whose binary encoding is S.
    full = (1 << (1 << n))-1
    at = [full//((1 << (1 << j))+1) << (1 << j) for j in range(n)]
    sizes = [0]*(n+1)
    for S in range(1<<n):
        sizes[S.bit_count()] |= 1 << S
    assert all(all(((at[i]>>S)&1)==((S>>i)&1) for i in range(n))
               for S in range(1<<n))
    def bad(B,x,r):
        a = (x,(x+r)%n)
        b = a
        def fail(i,j):
            return full ^ (at[j] & ~at[i])
        rows = [fail(*a)]
        for _ in range(1,n-1):
            a,b = tuple((B-i)%n for i in b),tuple((B+1-i)%n for i in a)
            rows.append(rows[-1] & fail(*a) & fail(*b))
        return rows
    for r in range(1,n):
        for s in range(r+1,n):
            if min(gcd(r,n),gcd(s,n))==1 or gcd(r,s,n)>1:
                continue
            worst = n*n
            for B in range(n):
                first = bad(B,0,r)
                for x in range(n):
                    other = bad(B,x,s)
                    saved = sum(not (a & b & size) for a,b in zip(first,other)
                                for size in sizes[2:n])
                    worst = min(worst,saved)
            print(n,r,s,worst)
            assert worst>=n-2


def cap(h,g):
    return (h+1)*g-1+g*sum(j*(2*h+1-2*j)//g for j in range(1,h+1))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    for n in (12,15):
        exact(n)
    for n in range(11,5001):
        for g in range(1,n+1):
            if n%g==0 and (g==1 or n//g>=5) and n not in (12,15):
                assert cap(1,g)+cap(2,g)<=n-2
    for d in range(2,101):
        t = 6*d-4
        for h in range(1,3*(d-1)+1):
            assert 3*((h+1)*t**2-1+h*(h+1)*(2*h+1)//6-h)<=2*(t**3-2)
            assert 3*(3*h*t)<=2*(t**3-2)
    print('budget checks passed')
