"""Standard library. Exact local checks for the two-test argument."""
from collections import Counter
from math import gcd

def offsets(L):
    return [(1 if L%2 else -1,i) for i in range(-((L-1)//2),L//2+1)]

def verify(g,A,B,k):
    assert gcd(A,B)==1
    m,l=g*A,g*B
    N=g*A*B
    n=k*N
    D=m+l-g
    Q=range(n)
    def inside(v):
        return all(v[x]==v[x%N] and
                   v[x]+v[(x+m+l)%n]==v[(x+m)%n]+v[(x+l)%n] for x in Q)
    # Rank n-2. Preserve row labels in the k=1 tests; for k>1
    # interchange two inputs so neither coordinate is preserved.
    f=[{m:0,l:m+l}.get(x,x) for x in Q]
    if k>1:
        f[1],f[2]=f[2],f[1]
    assert len(set(f))==n-2 and gcd(n,m)==m and gcd(n,l)==l
    assert all(f[x]%m==x%m for x in Q)==(k==1)
    # Mixed target supported in two different blocks.
    S=[int(x%m==0 or x%l==1) for x in Q]
    assert inside(S)
    weights=Counter(i+j for i in range(m) for j in range(0,l,g))
    assert min(weights[i] for i in range(D))>0
    cols=[[S[(e*x+i)%n] for x in Q] for e,i in offsets(D)]
    assert all(sum(weights[j]*v[x] for j,v in enumerate(cols))*n==
               sum(S)*sum(weights.values()) for x in Q)
    R=next(v for v in cols if v[0]!=v[l])
    C=next(v for v in cols if v[0]!=v[m])
    assert all(inside(v) for v in (R,C))
    if k>1:
        both=[x for x in Q if (R[x],C[x])==(R[0],C[0])]
        assert len(both)%k==0
        assert sum(y in both for y in f)==len(both)+1
    else:
        hist=lambda v: Counter(sum(v[x::m]) for x in range(m))
        h=sum(C[::m])
        assert 0<h<n//m and hist(C)[h]-hist([C[y] for y in f])[h]==2
    bad=next(v for v in (C,R) if not inside([v[y] for y in f]))
    # Find an expanding word f, placement, f, placement.
    for e,i in offsets(n-D):
        images=[f[(e*y+i)%n] for y in f]
        if sum(bad[x] for x in images)!=sum(S):
            gains=[sum(v[x] for x in images)-sum(S) for v in cols]
            assert sum(weights[j]*z for j,z in enumerate(gains))==0
            assert max(gains)>0
            break
    else: raise AssertionError('missing nonzero correlation')
    # All single-block binary column patterns, using the shortest
    # placement list in the split branch. Use one period l.
    count=0
    for block in range(g):
        for pattern in range(1,2**B-1):
            def bit(x):
                return (x%g==block) and bool(pattern>>(x%l//g)&1)
            assert any(bit(i)!=bit(e*m+i) for e,i in offsets(l-g))
            count+=1
    print((g,A,B,k),'degree',n,'target',sum(S),'gain',max(gains),'patterns',count)
    return count

if __name__=='__main__':
    cases=[(3,9,5,3),(5,7,9,3),(9,5,3,3),(3,9,5,1),(9,5,3,1)]
    print('total',sum(verify(*z) for g,a,b,k in cases for z in [(g,a,b,k),(g,b,a,k)]))
