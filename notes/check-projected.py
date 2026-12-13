from math import gcd
from itertools import product
from collections import deque, Counter

def imbalance(f):
    c=Counter(f)
    return [c[i]-1 for i in range(len(f))]

def check(p,q,a,b,i,j):
    P,Q=p**a,q**b
    n=P*Q
    d=p**i*q**j
    m=d//p
    L=(p-1)*m+P+Q
    h=[0]*n
    f=list(range(n))
    for t in range(0,p*m,m):
        for x,y in [(t+Q,t),(t+P,t+P+Q)]:
            assert h[x]==h[y]==0
            h[x],h[y]=-1,1
            f[x]=y
    assert h[0]==1 and h[1]==0
    f[0],f[1]=f[1],f[0]
    assert imbalance(f)==h
    assert imbalance([f[f[x]] for x in range(n)])==[u+(x==1)-(x==0) for x,u in enumerate(h)]
    A=set()
    for r,s in product(range(a+1),range(b+1)):
        t=p**r*q**s
        w=[sum(h[x::t]) for x in range(t)]
        for z in (p,q):
            if t%z==0:
                k=t//z
                w=[z*w[x]-sum(w[x%k::k]) for x in range(t)]
        if any(w): A.add(t)
    assert A=={p**r*q**s for r in range(1,a+1) for s in range(1,b+1)
               if r!=i or s>j}
    J={t for t in A if d%t}
    K=sum(n//gcd(n,x) in J for x in range(n))
    assert n-L-K==m-p**i-q**j>0
    if n>225: return
    letters=[[(z-x)%n for x in range(n)] for z in (L,L+1)]+[f]
    U=set(x for x,v in enumerate(h) if v)
    for _ in range(1,K):
        U.update({g[x] for g in letters for x in U})
    assert len(U)<=L+K<n
    inv=[]
    for g in letters:
        pre=[[] for _ in range(n)]
        for x,y in enumerate(g): pre[y].append(x)
        inv.append(pre)
    seen={(x,x) for x in range(n)}
    todo=deque(seen)
    while todo:
        x,y=todo.popleft()
        for pre in inv:
            for u in pre[x]:
                for v in pre[y]:
                    pair=(min(u,v),max(u,v))
                    if pair not in seen:
                        seen.add(pair)
                        todo.append(pair)
    assert len(seen)==n*(n+1)//2
    print(n,'K',K,'unreachable sites',n-len(U),'merged pairs',len(seen)-n)

def masks(n):
    p=next(x for x in range(2,n+1) if n%x==0)
    primes=[r for r in range(2,n+1) if n%r==0 and all(r%s for s in range(2,r))]
    total=0
    for bits in product(range(2),repeat=n):
        if min(bits)==max(bits): continue
        w=bits
        for r in primes:
            k=n//r
            w=[r*w[i]-sum(w[i%k::k]) for i in range(n)]
        if any(w): continue
        for t in range(1,n):
            b=sum(bits[i]<bits[(i+t)%n] for i in range(n))
            assert b==0 or b>=p
        total+=1
    print(n,'masks',total)

if __name__=='__main__':
    count=0
    for p,q in [(3,5),(3,7),(5,7)]:
        for a,b in [(3,1),(2,2),(3,2),(4,1)]:
            for i,j in product(range(2,a+1),range(1,b+1)):
                if (i,j)!=(a,b):
                    check(p,q,a,b,i,j)
                    count+=1
    print(count,'examples')
    for n in (9,12,15,16): masks(n)

    tests=0
    for n in range(4,31):
        for r in range(1,n):
            if gcd(r,n)!=1: continue
            for a in range(n):
                # x=0, y=r, reflections a-x and a+1-x.
                j=(n-2)//2
                b=(n-1)//2
                U=set(range(n))-{t%n for t in range(-j,j+1)}
                V=set(range(n))-{(a-r+t)%n for t in range(1-b,b+1)}
                for m in range(2,n):
                    if n%m: continue
                    bad={k for k in range(m,n,m) if any((u+k*r)%n in V for u in U)}
                    assert len(bad)<=1
                    tests+=1
    print('interval tests',tests)
