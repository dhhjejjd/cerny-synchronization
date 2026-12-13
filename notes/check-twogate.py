"""Python 3.10+. Test the inequalities and search actual return words."""
from itertools import combinations
from random import Random
from collections import Counter

def numerical():
    for p in range(11,502,2):
        for m in range(2,(p+1)//2):
            for f in range(p+1):
                r=p-m+2-(p-f)//m
                assert 3*r-6>p
                assert 4*r-6>p+f
    print('integer inequalities through 501')

def test(p,a,b):
    Y=set(range(p))
    n=len(a)
    def act(S,w):
        for letter in w:
            S={letter[x] for x in S}
        return S
    def find(start,limit):
        # Enumerate b followed by up to three blocks a^i b.
        S=act(start,[b])
        if S<=Y:
            return [b]
        level={frozenset(S):[b]}
        for _ in range(3):
            new={}
            for S,w in level.items():
                R=S
                for j in range(p):
                    v=w+[a]*j+[b]
                    if len(v)>limit:
                        break
                    T=frozenset(b[x] for x in R)
                    if T<=Y:
                        return v
                    if T not in new or len(new[T])>len(v):
                        new[T]=v
                    R={a[x] for x in R}
            level=new
    X=p
    G=[i for i in Y if b[i]==X]
    assert len(G)==2 and all(b[i] in Y for i in set(range(n))-set(G))
    d=(G[1]-G[0])%p
    M=Y-act(Y,[b])
    if any((i+d)%p in M for i in M):
        w=find(Y,p+1)
        assert w and len(act(Y,w))<p
        assert 1+(p-1)*(2*p-1)+n*(n-1)//2-1<=(n-1)**2
        return 'adjacent'
    w=find(Y,3*p-2)
    assert w and len(act(Y,w))<p
    t=X
    for i in range(p-1):
        if b[t] not in M:
            v=[b]+[a]*i+w
            kind='prefix'
            break
        t=a[t]
    else:
        v=[b]+find(act(range(n),[b]),3*p+1)
        kind='rare'
    assert len(v)<=4*p-3 and act(range(n),v)<=Y
    assert len(v)+(p-1)*(len(w)+p-2)<=(n-1)**2
    return kind

def sample():
    rng=Random(2718)
    stats=Counter()
    for p in (11,13,17,23):
        a=[(i+1)%p for i in range(p)]+[p+(i+1)%p for i in range(p)]
        for _ in range(400):
            u,v=sorted(rng.sample(range(p),2))
            m=rng.randint(2,p//2)
            M=rng.sample(range(p),m)
            if rng.randrange(2):
                M=[(u+2*i*(v-u))%p for i in range(m)]
            dest=sorted(set(range(p))-set(M))
            vals=dest+rng.choices(dest,k=m-2)
            rng.shuffle(vals)
            b=[p if i in (u,v) else vals.pop() for i in range(p)]
            b+=rng.choices(M if rng.randrange(2) else range(p),k=p)
            stats[test(p,a,b)]+=1
    print(stats)

if __name__=='__main__':
    numerical()
    sample()
