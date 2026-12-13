"""Exhaustive normalized binary instances on four and six states."""
from itertools import product
from collections import Counter

def image(S,w):
    for f in w:
        S={f[i] for i in S}
    return S

def shortest(S,a,b):
    start=frozenset(S)
    D={start:0}
    Q=[start]
    for T in Q:
        if len(T)==1:
            return D[T]
        for f in (a,b):
            U=frozenset(f[i] for i in T)
            if U not in D:
                D[U]=D[T]+1
                Q.append(U)
    return None

def test(p,a,b,g,x):
    n=len(a)
    Q=set(range(n))
    Y=set(range(p))
    B=[b]
    def A(j):
        return [a]*j
    def check(v,tag,w=None):
        assert image(Q,v)<=Y
        if w is None:
            if len(image(Y,v))<p:
                w=v
            else:
                for j in range(p):
                    candidate=B+A(j)+v
                    if len(image(Y,candidate))<p:
                        w=candidate
                        break
        if w is None:
            bound=len(v)+(p-1)*(n+len(v)-1)
        else:
            assert image(Y,w)<=Y and len(image(Y,w))<p
            bound=len(v)+(p-1)*len(w)+(p-2)*(p-1)
        assert bound<=(n-1)**2
        return tag
    if n==4:
        return 'four'
    if g not in Y:
        return check(B+B if x!=g else B+A(1)+B,'external')
    orbit=[]
    t=x
    while t not in Y and t not in orbit:
        orbit.append(t)
        t=a[t]
    if t in Y:
        return check(B+A(len(orbit)),'enters')
    if not Y<=set(b):
        z=min(Y-set(b))
        return check(B+A((g-z)%p)+B,'gap')
    if len(image(Y,B))<p:
        z=min(Y-image(Q,B+B))
        return check(B+B+A((g-z)%p)+B,'collision')
    y,=Y-image(Y,B)
    j=(g-y)%p
    i=next(i for i,t in enumerate(orbit) if b[t]!=y)
    v=B+A(i)+B+A(j)+B
    if i==j:
        return check(v,'equal',B+A(j)+B)
    return check(v,'boundary' if len(v)==2*p else 'regular')

for p in (2,3):
    n=2*p
    stats=Counter()
    total=0
    high=0
    for extra in product(range(n),repeat=p):
        a=tuple(range(1,p))+(0,)+extra
        for g,x in ((0,p),(p,p),(p,p+1)):
            for dest in product(range(p),repeat=n-1):
                total+=1
                b=dest[:g]+(x,)+dest[g:]
                rt=shortest(range(n),a,b)
                if rt is not None:
                    high=max(high,rt)
                    assert rt<=(n-1)**2
                    stats[test(p,a,b,g,x)]+=1
    print(n,total,sum(stats.values()),high,stats)

# Force the tight prefix length 2p. The test here only needs the
# explicit singular self-map, so no synchronization assumption is used.
for p in (5,7,11,17):
    a=tuple(i//p*p+(i+1)%p for i in range(2*p))
    for i,j in [(p-2,p-1),(p-1,p-2)]:
        y=(-j)%p
        inside=[p]+[z for z in range(p) if z!=y]
        for z in range(p):
            if z==y:
                continue
            outside=[y]*p
            outside[i]=z
            b=tuple(inside+outside)
            v=[b]+[a]*i+[b]+[a]*j+[b]
            assert len(v)==2*p and image(range(2*p),v)<=set(range(p))
            assert any(len(image(range(p),w))<p for w in [v,[b]+v,[b,a]+v])
            assert test(p,a,b,0,p)=='boundary'
print('tight prefixes passed')
