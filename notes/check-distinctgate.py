"""Python 3.10+. Exhaust the small matching lemma and build actual reset words."""
from itertools import combinations, permutations
from random import Random
from collections import Counter

def match(p,M,d,T):
    for q in permutations(T,3):
        if any(len({(y+s*d)%p for y,s in zip(q,signs)} & M)==3
               for signs in [(i,j,k) for i in (-1,1) for j in (-1,1) for k in (-1,1)]):
            return True
    return False

def small():
    count=0
    for p in (7,11,13,17):
        for m in range(3,p//2+1):
            for L in combinations(range(p),m):
                M=set(L)
                N={(z+s)%p for z in M for s in (-1,1)}
                if N&M:
                    continue
                for T in combinations(N,len(N)-m+2):
                    assert match(p,M,1,T)
                    count+=1
    print('minimal neighbor lists',count)

def image(S,w):
    for f in w:
        S={f[i] for i in S}
    return S

def verify(p,a,b):
    Y=set(range(p))
    Q=set(range(len(a)))
    B=[b]
    def block(j):
        return [a]*j+B
    X=image(Y,B)-Y
    M=Y-image(Y,B)
    assert len(X)==2 and len(image(Q-Y,B)-Y)==0
    assert sum(b[i] not in Y for i in Y)==2
    C=[image(X,block(i)) for i in range(p)]
    assert all(S<=Y for S in C)
    clean=next(i for i,S in enumerate(C) if not S&M)
    assert len(M)>=3 or all(not S&M for S in C)
    # Search for a return, trying fewer blocks first.
    level={frozenset(image(Y,B)):B}
    def search():
        nonlocal level
        for _ in range(3):
            new={}
            for S,path in level.items():
                R=S
                for i in range(p):
                    U=frozenset(b[t] for t in R)
                    if U<=Y:
                        assert len(U)<p
                        return path+block(i)
                    if U not in new:
                        new[U]=path+block(i)
                    R={a[t] for t in R}
            level=new
        raise AssertionError('missing return')
    w=search()
    assert len(w)<=3*p+1
    f=[next(iter(image([i],w))) for i in range(p)]
    y=max(Y,key=f.count)
    S={i for i in Y if f[i]==y}
    assert len(S)>=2
    reset=w
    while S!=Y:
        for j in range(p):
            T={i for i in Y if (f[i]+j)%p in S}
            if len(T)>len(S):
                reset=w+[a]*j+reset
                S=T
                break
        else:
            raise AssertionError('no expansion')
    full=B+[a]*clean+reset
    assert len(full)<=(2*p-1)**2 and len(image(Q,full))==1
    return w.count(b)

def trials():
    rng=Random(1301)
    counts=Counter()
    for p in (5,7,11,13,17,19,23):
        a=[(i+1)%p for i in range(p)]+[p+(i+1)%p for i in range(p)]
        for _ in range(180):
            g,h=sorted(rng.sample(range(p),2))
            m=rng.randint(2,p//2)
            M=rng.sample(range(p),m)
            if rng.randrange(2):
                M=[(g+2*i*(h-g))%p for i in range(m)]
            avail=sorted(set(range(p))-set(M))
            vals=avail+rng.choices(avail,k=m-2)
            rng.shuffle(vals)
            b=[p if i==g else p+1 if i==h else vals.pop() for i in range(p)]
            refill=p>=17 and m>=3
            outside=rng.choices(M if refill else avail,k=p)
            j=rng.randrange(p)
            outside[j],outside[(j+1)%p]=rng.choices(avail,k=2)
            b+=outside
            counts[refill,verify(p,a,b)]+=1
    print('refills, b count',counts)

if __name__=='__main__':
    small()
    trials()
