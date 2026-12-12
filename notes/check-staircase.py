"""Exact component checks for the two-prime theorem. Python standard library."""
from itertools import combinations, combinations_with_replacement, product
from math import gcd
from collections import Counter
from functools import cache

@cache
def divs(r):
    return [d for d in range(1,r+1) if r%d==0]

@cache
def phi(r):
    return sum(gcd(i,r)==1 for i in range(r))

def products(p,q,a,b):
    count=0
    for size in range(1,min(a,b)+2):
        for I in combinations(range(a+1),size):
            for J in combinations(range(b+1),size):
                orders=[p**i*q**j for i,j in zip(I,reversed(J))]
                divisors=set().union(*(divs(t) for t in orders))
                d=sum(phi(r) for r in divisors)
                w=[1]*orders[0]
                for x,y in zip(orders,orders[1:]):
                    h=gcd(x,y)
                    # Sliding sum along each residue modulo h.
                    old=w
                    w=[0]*(len(old)+y-h)
                    for i in range(len(w)):
                        w[i]=(old[i] if i<len(old) else 0)+(w[i-h] if i>=h else 0)-(old[i-y] if i>=y else 0)
                assert len(w)==d and min(w)>0
                for r in divisors-{1}:
                    assert r==1 or len({sum(w[i::r]) for i in range(r)})==1
                count+=1
    return count

@cache
def cyclo(r):
    f=[-1]+[0]*(r-1)+[1]
    for d in divs(r)[:-1]:
        g=cyclo(d)
        quotient=[0]*(len(f)-len(g)+1)
        for j in reversed(range(len(quotient))):
            quotient[j]=f[j+len(g)-1]
            for i,z in enumerate(g): f[i+j]-=quotient[j]*z
        assert not any(f)
        f=quotient
    return f

def chords(r):
    # Powers modulo the cyclotomic polynomial, using exact integers.
    poly=cyclo(r)
    v=[1]+[0]*(len(poly)-2)
    cols=[]
    for _ in range(r):
        cols.append(v)
        v=[x-v[-1]*c for x,c in zip([0]+v[:-1],poly)]
    sums=set()
    for x,y in combinations_with_replacement(cols,2):
        z=tuple(a+b for a,b in zip(x,y))
        assert z not in sums
        sums.add(z)
    return len(sums)

def histogram(p,q,a,b):
    P,Q=p**a,q**b
    n=P*Q
    count=0
    for i,j in product(range(a),range(b)):
        m,l=P*q**j,Q*p**i
        f=[{m:0,l:m+l}.get(x,x) for x in range(n)]
        assert len(set(f))==n-2
        for s in range(j+1):
            r=P*q**s
            assert all(x%r==y%r for x,y in enumerate(f))
            v=[int(y%Q==0) for y in f]
            hist=Counter(sum(v[x::r]) for x in range(r))
            assert hist[2]==1 and n//r>2
            # Independent failure of an additive rectangle identity.
            h=n//p
            assert any(v[x]+v[(x+r+h)%n]!=v[(x+r)%n]+v[(x+h)%n] for x in range(n))
            count+=1
    return count

if __name__=='__main__':
    cases=[(3,5,4,3),(5,3,3,4),(3,7,3,2),(7,3,2,3)]
    print('weighted lists',sum(products(*c) for c in cases))
    print('chord pairs',sum(chords(t) for t in range(3,102,2)))
    print('histograms',sum(histogram(*c) for c in cases))

def witness():
    n,m,l,g=675,135,225,45
    D=m+l-g
    f=[{m:0,l:m+l,1:2,2:1}.get(x,x) for x in range(n)]
    assert len(set(f))==n-2
    assert all(f[1]%t!=f[1+t]%t for t in (m,l))
    target=[int(x%m==0 or x%l==1) for x in range(n)]
    def options(L):
        for i in range(-((L-1)//2),L//2+1):
            if L%2: yield 1,i,2*abs(i)
            else: yield -1,i,abs(2*i-1)
    for e,i,u in options(n-D):
        v=[f[(e*y+i)%n] for y in f]
        for r,j,w in options(D):
            size=sum(target[(r*x+j)%n] for x in v)
            if size>sum(target):
                assert u+w+2<=n
                print('witness',i,j,'length',u+w+2,'sizes',sum(target),size)
                return
    raise AssertionError('no witness')

if __name__=='__main__':
    witness()
