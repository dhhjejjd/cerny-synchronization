from itertools import product
from math import prod, gcd
from collections import Counter
from random import Random

def phi(d):
    return sum(gcd(i,d)==1 for i in range(d))

def profile(n,v):
    assert sum(v)==0 and min(v)==-1
    s=min(sum(x>0 for x in v),sum(x<0 for x in v))
    A=set()
    G=set()
    for d in range(2,n+1):
        if n%d: continue
        u=[sum(v[i::d]) for i in range(d)]
        if not any(u): continue
        w=u
        for r in (3,5):
            if d%r==0:
                m=d//r
                w=[r*w[i]-sum(w[i%m::m]) for i in range(d)]
        (A if any(w) else G).add(d)
    P={t for t in A if t%15}
    for r in (3,5):
        t=r
        lower=0
        while t<=n and n%t==0:
            if t in P: lower=max(1,lower)
            else: lower*=r
            assert lower<=sum(sum(v[i::t])>0 for i in range(t))
            assert lower<=sum(sum(v[i::t])<0 for i in range(t))
            t*=r
    for d in G:
        if not any(d%t==0 for t in P): assert s>=6
    return A,G

def spectra(p,q,a,b):
    n=p**a*q**b
    div=[p**i*q**j for i,j in product(range(a+1),range(b+1)) if i+j]
    pp={p**i:p for i in range(1,a+1)}
    pp.update({q**i:q for i in range(1,b+1)})
    F={d:phi(d) for d in div}
    total=multi=0
    for bits in product((0,1),repeat=len(div)):
        A={d for d,x in zip(div,bits) if x}
        G={d for d in div if d not in A and any(d%t==0 for t in A)}
        M={d for d in G if not any(e!=d and e%d==0 for e in G)}
        P=A & pp.keys()
        if not M or not all(any(d%t==0 for t in P) for d in M): continue
        D=prod(pp[t] for t in P)
        R=max(F[d] for d in M)
        E=sum(F[t] for t in A if any(d%t==0 for d in M))
        if n in G: E=n-F[n]-1
        assert 8*E<=7*len(M)*R
        if 3*E<=2*D*R:
            assert (2*n-3)*R >= 3*(n//D-1)*E
            total+=1
            multi+=len(M)>1
    return total,multi

if __name__=='__main__':
    rng=Random(1903)
    counts=Counter()
    for n in (15,45,75,225):
        for s in range(1,7):
            for _ in range(500):
                v=[0]*n
                pos=rng.sample(range(n),s)
                for x in pos: v[x]=1
                m=rng.randint(s,min(n-s,3*s))
                for _ in range(m-s): v[rng.choice(pos)]+=1
                for x in rng.sample([x for x in range(n) if not v[x]],m): v[x]=-1
                A,G=profile(n,v)
                counts[bool(G)]+=1
    print('random profiles by gap presence',counts)
    v=[(int(i%3==0)-int(i%3==1))*(int(i%5==0)-int(i%5==1)) for i in range(45)]
    assert profile(45,v)==({15},{45})
    assert sum(x>0 for x in v)==sum(x<0 for x in v)==6
    v=[int(i%3==0)-int(i%3==1) for i in range(225)]
    for i,x in [(2,1),(77,-1),(47,-1),(122,1)]: v[i]+=x
    A,G=profile(225,v)
    assert A=={3,225} and {d for d in G if not any(e!=d and e%d==0 for e in G)}=={45,75}
    print('two maximal gaps',sorted(G))
    # Every {-1,0,1} array on a 3 by 5 grid with zero row and
    # column sums, repeated along the last 3-digit at n=45.
    rows=[r for r in product((-1,0,1),repeat=5) if sum(r)==0]
    checks=0
    for x,y in product(rows,repeat=2):
        z=tuple(-a-b for a,b in zip(x,y))
        if not any(x+y) or max(map(abs,z))>1: continue
        v=[(x,y,z)[i%3][i%5] for i in range(45)]
        assert profile(45,v)==({15},{45})
        checks+=1
    print('repeated zero-margin arrays',checks)
    for args in [(3,5,3,3),(3,7,3,2),(5,7,2,2)]:
        print(args,spectra(*args))
