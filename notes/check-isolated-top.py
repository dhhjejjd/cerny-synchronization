"""Exact integer checks for isolated-top.md; Python 3.10+."""
from math import gcd
from itertools import combinations

def orders(v):
    n=len(v)
    E={}
    for d in range(1,n+1):
        if n%d==0:
            E[d]=d*sum(sum(v[i::d])**2 for i in range(d))-sum(x for j,x in E.items() if d%j==0)
            assert E[d]>=0
    return {d for d,x in E.items() if x}

def example(p,q,a,beta=1):
    n=p**a*q**beta
    m=p*q**beta
    u,v=n//p,n//q
    off=m//p+m//q
    z=next(j for j in range(n) if j%p not in (0,off%p) and (2*j+u+v-off)%n)
    h=[0]*n
    for i in list(range(0,n,m))+[z]:
        b,c=(m//p,m//q) if i!=z else (u,v)
        for t,s in [(0,1),(b,-1),(c,-1),(b+c,1)]:
            h[(i+t)%n]+=s
    assert min(h)==-1 and max(h)==1
    f=[y for y,r in enumerate(h) for _ in range(1+r)]
    A=[(off-i)%n for i in range(n)]
    B=[(off+1-i)%n for i in range(n)]
    def imb(w):
        r=[-1]*n
        for y in w:r[y]+=1
        return r
    assert imb(f)==h and orders(h)=={m,n}
    assert orders([x-y for x,y in zip(h,imb([A[i] for i in f]))])=={n}
    if n<=500:
        rev=[[] for _ in range(n*n)]
        for i,j in combinations(range(n),2):
            for g in (A,B,f):
                x,y=sorted((g[i],g[j]))
                rev[x*n+y].append(i*n+j)
        todo=[i*(n+1) for i in range(n)]
        D=dict.fromkeys(todo,0)
        for k in todo:
            for j in rev[k]:
                if j not in D:
                    D[j]=1+D[k]
                    todo.append(j)
        print(n,z,len(D),n*(n+1)//2,max(D.values()))
        assert len(D)==n*(n+1)//2

def budget(p,q,a,beta=1):
    m=p*q**beta
    n=p**a*q**beta
    t=n//p
    F=(p-1)*(q-1)
    assert (F-1)*(t-m)>=n
    if n<10000:
        def gap(k):
            return all((k-q*i)%p or k<q*i for i in range(p))
        assert sum(gap(k) or gap(n-k) for k in range(1,n))==F
    return (n-1)**2-(F-1)*(t-m)+n-F-1

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    primes=(3,5,7,11,13,17,19,23)
    for p in primes:
        for q in primes:
            if p!=q:
                for a in range(3,13):
                    for beta in range(1,5):
                        n=p**a*q**beta
                        assert budget(p,q,a,beta)<=(n-1)**2
    for p,q,a in [(3,5,3),(3,7,3),(3,11,3),(5,3,3),(3,5,4),(7,3,3),(5,7,4)]:
        example(p,q,a)
    for args in [(3,5,3,2),(5,3,3,2),(3,5,3,3)]:
        example(*args)
    print('budget at n=135:',budget(3,5,3))
