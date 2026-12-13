"""Python 3.10+, no third-party packages. Words are tuples of letter indices."""
from itertools import combinations,product

def small(S,h):
    for j in range(1,min(h,len(S))+1):
        for f in combinations(S,j):
            yield frozenset(f)

def bound(T,order,policy,h):
    # policy[e] contains (word length, nonloop edge image dictionary) pairs.
    assert h>=1
    rank={e:i for i,e in enumerate(order)}
    D={F:0 for F in small(T,h)}
    answer=0
    for _ in range(len(T)):
        V={}
        for p in order:
            if frozenset([p]) not in D: continue
            for length,mapping in policy[p]:
                assert p not in mapping
                answer=max(answer,D[frozenset([p])]+length)
                for F in D:
                    if any(rank[e]<=rank[p] for e in F): continue
                    c=min(D.get(J,-1) for J in small(F|{p},h))
                    if c<0: continue
                    G=frozenset(mapping[e] for e in F if e in mapping)
                    if G: V[G]=max(V.get(G,0),c+length)
        D=V
    return answer

def exact(T,order,policy):
    cache={frozenset():0}
    def rec(S):
        if S not in cache:
            p=next(x for x in order if x in S)
            cache[S]=max(l+rec(frozenset(f[e] for e in S if e in f))
                         for l,f in policy[p])
        return cache[S]
    return max(rec(S) for S in small(T,len(T)))

def image(A,P,w):
    f={}
    for e in P:
        x,y=e
        for i in w:x,y=A[i][x],A[i][y]
        if x!=y:f[e]=tuple(sorted((x,y)))
    return len(w),f

def shortest(A):
    pairs=list(combinations(range(len(A[0])),2))
    W={}
    while len(W)<len(pairs):
        old=W.copy()
        for x,y in pairs:
            if (x,y) in old:continue
            for i,a in enumerate(A):
                f=tuple(sorted((a[x],a[y])))
                if f[0]==f[1] or f in old:
                    W[x,y]=(i,)+old.get(f,())
                    break
        if old==W:return None
    return W

def six():
    A=((1,3,4,0,5,2),(2,2,1,3,4,5))
    W=shortest(A)
    P=[(1,3),(4,5),(2,5),(2,4),(1,5)]
    P.extend(e for e in sorted(W) if e not in P)
    T=[P[i] for i in (0,2,3,4)]
    policy={e:[image(A,P,W[e])] for e in P}
    assert set(A[1])=={1,2,3,4,5}
    B=[bound(T,P,policy,h) for h in range(1,5)]
    print('six-state after prefix',B)
    assert B==[29,24,24,24] and exact(T,P,policy)==24

def gap(t,h):
    labels=list(combinations(range(t),h))
    u=len(labels)
    Q=list(range(1+u+2*t))
    P=[(0,x) for x in Q[1:]]
    T=P[:u+t]
    prefix=Q[:1+u+t]+[0]*t
    assert set(prefix)==set(range(1+u+t))
    policy={}
    for p,J in zip(P,labels):
        a=Q.copy()
        for i in range(1,u+t+1):a[i]=0
        for j in J:a[1+u+j]=1+u+t+j
        policy[p]=[image([a],P,(0,))]
    for p in P[u:u+t]:
        policy[p]=[image([[0]*(1+u+t)+Q[1+u+t:]],P,(0,))]
    for p in P[u+t:]:
        a=Q.copy()
        a[p[1]]=0
        policy[p]=[image([a],P,(0,))]
    assert bound(T,P,policy,h)==t+1
    assert bound(T,P,policy,h+1)==exact(T,P,policy)==h+1

def exhaustive(n):
    count=0
    for A in combinations(product(range(n),repeat=n),2):
        W=shortest(A)
        if W is None:continue
        P=sorted(W,key=lambda e:(len(W[e]),e))
        T=[(0,x) for x in range(1,n)]
        policy={e:[image(A,P,W[e])] for e in P}
        B=[bound(T,P,policy,h) for h in range(1,n)]
        assert B==sorted(B,reverse=True) and B[-1]==exact(T,P,policy)
        count+=1
    print('exhaustive',n,count)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    six()
    for t in range(2,6):
        for h in range(1,t):gap(t,h)
    print('gap family passed')
    for n in (2,3,4):exhaustive(n)
