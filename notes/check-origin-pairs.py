"""Python 3.10+, no dependencies. Edges are tuples, trace records are triples."""
from itertools import combinations,product
from functools import lru_cache

def traces(origins,P,policy,r):
    # Slots hold a current pair or a completed record ('paid',round,cost).
    rank={p:i for i,p in enumerate(P)}
    layer={tuple(origins)}
    done=set()
    for i in range(1,r+1):
        out=set()
        for s in layer:
            active=[p for p in s if p in rank]
            for p in P[:1+min(rank[e] for e in active)]:
                for cost,f in policy[p]:
                    if s.count(p)>1:continue
                    v=tuple(x if x not in rank else ('paid',i,cost)
                            if x==p else f.get(x) for x in s)
                    if None in v:continue
                    if all(x not in rank for x in v):done.add(v)
                    else:out.add(v)
        layer=out
        if not layer:break
    return done

def packing(T,P,policy):
    r=len(T)
    one={p:[x for x, in traces([p],P,policy,r)] for p in T}
    two={(p,q):traces([p,q],P,policy,r) for p,q in combinations(T,2)}
    def rec(i,X):
        if i==r:return sum(x[2] for x in X.values())
        p=T[i]
        best=rec(i+1,X)
        for x in one[p]:
            if all((y,x) in two[q,p] for q,y in X.items()):
                best=max(best,rec(i+1,{**X,p:x}))
        return best
    return rec(0,{})

def exact(T,P,policy):
    @lru_cache(None)
    def run(S):
        if not S:return 0
        e=next(p for p in P if p in S)
        return max(c+run(frozenset(f[p] for p in S if p in f)) for c,f in policy[e])
    return max(run(frozenset(U)) for i in range(len(T)+1) for U in combinations(T,i))

def shortest(A):
    P=list(combinations(range(len(A[0])),2))
    W={}
    while len(W)<len(P):
        old=W.copy()
        for x,y in P:
            if (x,y) in old:continue
            for i,a in enumerate(A):
                f=tuple(sorted((a[x],a[y])))
                if f[0]==f[1] or f in old:
                    W[x,y]=(i,)+old.get(f,())
                    break
        if old==W:return None
    policy={}
    for e,w in W.items():
        f={}
        for x,y in P:
            a,b=x,y
            for i in w:a,b=A[i][a],A[i][b]
            if a!=b:f[x,y]=tuple(sorted((a,b)))
        assert e not in f
        policy[e]=[(len(w),f)]
    return policy

def six():
    A=((1,3,4,0,5,2),(2,2,1,3,4,5))
    policy=shortest(A)
    P=[(1,3),(4,5),(2,5),(2,4),(1,5)]
    P.extend(e for e in sorted(policy) if e not in P)
    T=[P[i] for i in (0,2,3,4)]
    assert packing(T,P,policy)==exact(T,P,policy)==24
    print('six-state bound after prefix: 24')

def graph_tests(n):
    T=[(0,i+1) for i in range(n)]
    pairs=list(combinations(T,2))
    for bits in product((0,1),repeat=len(pairs)):
        E=[e for e,b in zip(pairs,bits) if b]
        policy={v:[(1,{w:w for w in T if v!=w and tuple(sorted((v,w))) not in E})] for v in T}
        alpha=max(j for j in range(n+1) for S in combinations(T,j)
                  if not any(x in S and y in S for x,y in E))
        assert packing(T,T,policy)==exact(T,T,policy)==alpha
    print('graphs',n,2**len(pairs))

def exhaustive(n):
    count=tight=0
    for A in combinations(product(range(n),repeat=n),2):
        policy=shortest(A)
        if policy is None:continue
        T=[(0,i) for i in range(1,n)]
        P=sorted(policy,key=lambda e:(policy[e][0][0],e))
        a=packing(T,P,policy)
        b=exact(T,P,policy)
        assert a>=b
        count+=1
        tight+=a==b
    print('degree, tested, exact',n,count,tight)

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


def separation():
    for h,t in [(1,10),(2,6),(3,4)]:
        k=h+1
        T=[(0,i+1) for i in range(k*t)]
        policy={p:[(1,{q:q for q in T if q[1]%k!=p[1]%k})] for p in T}
        b=bound(T,T,policy,h)
        assert b>=t
        for p,q in combinations(T,2):
            if p[1]%k==q[1]%k:
                assert not traces([p,q],T,policy,len(T))
        print('width, blocks, history bound, clique cover',h,t,b,k)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    six()
    separation()
    for n in range(1,6):graph_tests(n)
    for n in range(2,5):exhaustive(n)
