"""Exact checks for the two overlapping periods lemma. Python standard library."""
from itertools import combinations_with_replacement, product
from math import gcd
from collections import Counter

def placements(L):
    # reflections -x,1-x, offsets 1-r,...,r for L=2r
    return [(1 if L%2 else -1,i) for i in range(-((L-1)//2),L//2+1)]

def sparse(t,p):
    # Every difference of two bags of size two, via exact primitive projections.
    q=t//p
    signatures=set()
    for a,b in combinations_with_replacement(range(t),2):
        v=[int(i==a)+int(i==b) for i in range(t)]
        if p==q:
            sig=tuple(v[i]-v[i%p] for i in range(t))
        else:
            sig=tuple(v[i]-v[(i+p)%t]-v[(i+q)%t]+v[(i+p+q)%t] for i in range(t))
        assert sig not in signatures
        signatures.add(sig)
    return len(signatures)

def check(g,A,B,k):
    m,l=g*A,g*B
    n=g*A*B*k
    D=m+l-g
    Q=range(n)
    a,b,c,d=0,m+l,m,l
    assert gcd(n,c,b-d)==m and gcd(n,d,b-c)==l
    f=[{c:a,d:b}.get(x,x) for x in Q]
    # W membership: equal copies of each cell, additive on every grid.
    def inside(v):
        return all(v[i]==v[i%(n//k)] and
                   v[i]+v[(i+m+l)%n]==v[(i+m)%n]+v[(i+l)%n] for i in Q)
    # f fixes row labels, u varies with the column only.
    assert all(f[i]%m==i%m for i in Q)
    # Every binary nonconstant colouring of the columns of one block.
    tried=0
    for block in range(g):
        for mask in range(1,2**B-1):
            u=[int(i%g==block and mask>>(i%l//g)&1) for i in Q]
            assert inside(u)
            for sign,off in placements(l-g):
                w=[u[(sign*y+off)%n] for y in Q]
                if w[0]!=w[m]:
                    assert not inside([w[f[x]] for x in Q])
                    break
            else: raise AssertionError('no separating placement')
            tried+=1
    # Mixed binary S. Verify the weighted placement average, find and
    # replay an expanding word, independently of the histogram test.
    S=[int(x%m==0 or x%l==1) for x in Q]
    assert inside(S)
    weights=Counter(i+j for i in range(m) for j in range(0,l,g))
    assert set(weights)==set(range(D))
    cols=[[S[(sign*f[x]+off)%n] for x in Q] for sign,off in placements(D)]
    assert all(sum(weights[j]*col[x] for j,col in enumerate(cols))*n==
               sum(S)*sum(weights.values()) for x in Q)
    assert all(sum(v)==sum(S) for v in cols)
    assert any(not inside(v) for v in cols)
    for s,i in placements(n-D):
        for j,(r,h) in enumerate(placements(D)):
            gain=sum(S[(r*f[(s*f[x]+i)%n]+h)%n] for x in Q)-sum(S)
            if gain>0:
                length=2+(2*abs(i) if s==1 else abs(2*i-1))+(2*abs(h) if r==1 else abs(2*h-1))
                assert length<=n
                print((g,A,B,k),'n',n,'colourings',tried,'mixed',sum(S),'gain',gain,'length',length,'offsets',i,h)
                return tried
    raise AssertionError('no expansion')

if __name__=='__main__':
    cases=[(3,3,5,1),(3,3,7,1),(5,5,3,1),(3,5,7,1),(5,3,7,1),(7,3,5,1),(3,3,5,3)]
    cases+= [(g,b,a,k) for g,a,b,k in cases]
    print('bags',sum(sparse(t,p) for t,p in sorted({(g*a,g) for g,a,b,k in cases})))
    print('colourings',sum(check(*args) for args in cases))
