"""Exact inverse distances. Run with Python 3.10 or newer."""
from collections import Counter,deque
from itertools import combinations,product

def profile(A):
    n=len(A[0])
    full=(1<<n)-1
    masks=range(1,full)
    pre=[[] for _ in range(full+1)]
    for f in A:
        for S in masks:
            T=sum(1<<i for i,y in enumerate(f) if S>>y&1)
            pre[T].append(S)
    def dist(seeds):
        D=dict.fromkeys(seeds,0)
        q=deque(D)
        while q:
            last=q.popleft()
            for x in pre[last]:
                if x not in D:
                    D[x]=1+D[last]
                    q.append(x)
        return D
    reset=dist([full])
    if len(reset)!=full: return None
    J,E,bad={},{},set()
    for k in range(1,n):
        a=dist(x for x in range(full+1) if x.bit_count()!=k)
        b=dist(x for x in range(full+1) if x.bit_count()>k)
        for x in masks:
            if x.bit_count()==k: J[x],E[x]=a[x],b[x]
    for x in masks:
        if E[x]>J[x]: bad.add(x)
    rt=min(reset[1<<i] for i in range(n))
    h=max(J.values())
    delay=[max(E[x]-i for x in masks if J[x]==i) for i in range(1,h+1)]
    budget=1
    for k in range(1,n):
        B=[x for x in masks if x.bit_count()==k]
        depths={J[x] for x in B if x in bad}
        z=max(depths,default=0)
        assert depths==set(range(1,z+1))
        M=max(J[x] for x in B)
        price=max(M,z+delay[0] if z else 0)
        assert max(E[x] for x in B)<=price
        if k>1: budget+=price
    assert rt<=budget
    return h,delay,rt,E,J


def family(m,n):
    g=[(i+1)%(2*m) if i<2*m else i for i in range(n)]
    f=list(range(n))
    f[0],f[m]=2*m,0
    for i in range(2*m,n): f[i]=(i+1)%n
    return f,g

if __name__=='__main__':
    for n in range(2,5):
        print(n,sum(profile(A)!=None for A in combinations(product(range(n),repeat=n),2)))
    count=0
    for n in range(6,16):
        for m in range(2,n//3+1):
            h,L,rt,E,J=profile(family(m,n))
            assert h==n-2*m+1 and L==[m]*h
            F=(1<<n)-1
            prices=[]
            for k in range(1,n):
                expected=max(2*m+1,n-k-2*m+2,k-m+2)
                exact=max(E[x] for x in E if x.bit_count()==k)
                assert exact<=expected,(m,n,k,exact,expected)
                prices.append(expected)
            for r in range(1,n-2*m+1):
                for i in range(1,n-2*m-r+3):
                    start=2*m+i-2
                    holes=[0]+list(range(2*m,2*m+r-1)) if i==1 else range(start,start+r)
                    x=F-sum(1<<y for y in holes)
                    assert (J[x],E[x])==(i,i+m),(m,n,r,i,J[x],E[x])
                    count+=1
            if n==15: print('n,m,rt,new,uniform',n,m,rt,1+sum(prices[1:]),1+(n-2)*(h+m))
    print('plateau instances',count)
    from math import isqrt
    patterns=0
    for n in range(3,13):
        for d in range(isqrt(2*n*n)-n+1):
            for signs in product((0,1),repeat=n-1-(n-d)//2):
                B=set(range(2,n))
                z={k:0 for k in B}
                for i in range(1,n):
                    if 2*i>n-d:
                        sign=signs[i-1-(n-d)//2]
                        B={k for k in B if (k>=i if sign else n-k>=i)}
                    for k in B: z[k]=i
                assert sum(max(k,n-k,z[k]+d) for k in z)<=sum(max(n-k,k+d) for k in z)
                patterns+=1
    print('orientation patterns',patterns)
    for n in range(3,1001):
        d=isqrt(2*n*n)-n
        assert 1+sum(max(n-k,k+d) for k in range(2,n))<=(n-1)**2
