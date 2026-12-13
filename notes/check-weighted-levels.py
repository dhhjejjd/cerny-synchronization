"""Python 3.10+. Exact two-letter tests."""
from itertools import combinations,product
from collections import deque
from math import isqrt

def reserve(B,b):
    return sum(max(0,B+2-min(2**u,(u+1)**2))
               for u in range(2,min(b,isqrt(B+2))+1,2))

def bfs(rev,seeds):
    D=dict.fromkeys(seeds,0)
    Q=deque(D)
    while Q:
        x=Q.popleft()
        for v in rev[x]:
            if v not in D:
                D[v]=D[x]+1
                Q.append(v)
    return D

def check(n):
    F=(1<<n)-1
    letters=list(product(range(n),repeat=n))
    pre={a:[sum(1<<i for i,y in enumerate(a) if S>>y&1) for S in range(F+1)] for a in letters}
    count=edges=0
    for w in product((1,2),repeat=n):
        if min(w)==2: continue
        W=[sum(w[i] for i in range(n) if S>>i&1) for S in range(F+1)]
        N,M=sum(w),max(w)
        h={a:[W[pre[a][1<<i]]-w[i] for i in range(n)] for a in letters}
        for a,b in combinations(letters,2):
            if not any(h[a]) or any(x+y for x,y in zip(h[a],h[b])): continue
            rev=[[] for _ in W]
            for f in (a,b):
                for S,T in enumerate(pre[f]): rev[T].append(S)
            R=bfs(rev,[F])
            if len(R)!=F: continue
            count+=1
            E={}
            for k in set(W)-{0,N}:
                D=bfs(rev,[S for S in R if W[S]>k])
                E.update({S:D[S] for S in R if W[S]==k})
            U={S for S in range(F+1) if W[S]==W[pre[a][S]]}
            edge=sum(bool(x) for x in h[a])==2
            edges+=edge
            T=N-M
            i=1
            while len(U)>2:
                sizes={W[S] for S in U if M<=W[S]<N}
                assert len(sizes)<=min(N-M,2**(n-i)-2)
                V={S for S in U if pre[a][S] in U and pre[b][S] in U}
                assert V<U
                assert all(E[S]==i+1 for S in U-V)
                T+=len(sizes)
                U=V
                i+=1
            assert min(R[1<<j] for j in range(n) if w[j]==M)<=T
            if edge: assert T<=(N-M)*(n-1)-reserve(N-M,n-1)
    print(n,count,edges)

def family(m):
    n=36*m*m
    L=n-m
    w=[1]*L+[2]*m
    f=list(range(1,L+1))+[0]+list(range(L+1,n))
    g=[L]+list(range(1,L))+list(range(L+1,n))+[L]
    for a,s in [(f,1),(g,-1)]:
        h=[-v for v in w]
        for j,y in enumerate(a): h[y]+=w[j]
        assert h[0]==s and h[L]==-s and sum(map(abs,h))==2
    B=n+m-2
    assert B*(n-1)-reserve(B,n-1)<=(n-1)**2<B*(n-1)

if __name__=='__main__':
    if not __debug__: raise RuntimeError('enable assertions')
    for n in range(2,5): check(n)
    for m in range(5,51): family(m)
    print('family parameters passed')
