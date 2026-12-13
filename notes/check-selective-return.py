"""Exact tests for selective-return.md, Python 3.10+."""
from collections import deque
from itertools import product

def bfs(rev,seeds):
    D=dict.fromkeys(seeds,0)
    todo=deque(D)
    while todo:
        x=todo.popleft()
        for y in rev[x]:
            if y not in D:
                D[y]=1+D[x]
                todo.append(y)
    return D

def check(k,m):
    n=k+m
    F=1<<n
    H=(1<<k)-1
    pi=list(range(k))+[0]*m
    cycle=[(i+1)%k if i<k else i for i in range(n)]
    drains=[]
    for i in range(k,n):
        f=list(range(n))
        f[i]=0 if i==k else i-1
        drains.append(f)
    def pre(f):
        return [sum(1<<i for i,x in enumerate(f) if S>>x&1) for S in range(F)]
    base=[pre(f) for f in drains+[cycle]]
    def cost(s):
        j=min(m,s)
        return j*m-j*(j-1)//2
    answer=0
    maxrt=0
    for a in product(range(n),repeat=n):
        rev=[[] for _ in range(F)]
        for row in base+[pre(a)]:
            for s,t in enumerate(row):
                rev[t].append(s)
        # Forward inverse steps S -> preimage(S); rev reverses these.
        R=bfs(rev,[F-1])
        rt=min(R.get(1<<i,F) for i in range(n))
        if rt==F: continue
        answer+=1
        maxrt=max(maxrt,rt)
        assert rt<=cost(m)+sum(n+k-2+cost(s+1) for s in range(1,k))
        for s in range(1,k):
            E=bfs(rev,[S for S in range(F) if (S&H).bit_count()>s])
            for S in range(F):
                if (S&H).bit_count()!=s: continue
                assert E[S]<=n+k-2+cost(s+1)
                # Short prefix followed by a virtual return and a cycle power.
                V=[sum(1<<x for x in range(n) if S>>((pi[x]+j)%k)&1) for j in range(k)]
                assert min(E[T] for T in V)<=n-1
    print(k,m,answer,maxrt)
    assert answer

if __name__=='__main__':
    if not __debug__: raise RuntimeError('enable assertions')
    for pair in [(2,2),(3,1),(3,2),(4,1)]: check(*pair)
    for k in range(2,1000):
        n=k*k+3*k
        m=n-k
        assert m*(m+1)//2+(k-1)*(n+k-2)+m*(k-1)*(k+2)//2 <= (n-1)**2
