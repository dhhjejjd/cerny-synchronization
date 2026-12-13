"""Check the neutral move and replay the resulting reset words. Python 3.10+."""
from random import Random


def sample(p,r,rng):
    X=rng.sample(range(p),p)
    Y=rng.sample(range(p,2*p),p)
    D=rng.sample(range(p,2*p),r)
    f=[-1]*(2*p)
    for j in range(2*r):
        f[X[j]]=D[j//2]
    for i in X[2*r:]+Y[:r]:
        f[i]=rng.randrange(p)
    for i,y in zip(Y[r:],sorted(set(Y)-set(D))):
        f[i]=y
    return f,D


def mass(S,p):
    return len(S)+sum(x>=p for x in S)


def expand(p,f,S):
    def pull(T):
        return {x for x,y in enumerate(f) if y in T}
    def rot(T):
        return {x//p*p+(x-1)%p for x in T}
    M=mass(S,p)
    x=len({i for i in S if i<p})
    y=len(S)-x
    pieces=[]
    if x in (0,p):
        r=sum(i<p for i in f[p:])
        U=S
        for j in range(p):
            T=pull(U)
            if 0<sum(i<p for i in T)<p:
                break
            U=rot(U)
        assert mass(T,p)==M
        assert j<=max(0,(p-y if x==0 else y)-r+1)
        pieces.append(j)
        S=T
    for j in range(p):
        T=pull(S)
        if mass(T,p)>M:
            break
        S=rot(S)
    assert mass(T,p)>M
    pieces.append(j)
    if x==0 and 4*sum(i<p for i in f[p:])<p-1:
        assert mass(T,p)!=M+1 or sum(i<p for i in T)<p
    return T,pieces


def replay(p,f,D,H):
    m=2*p
    a=[i//p*p+(i+1)%p for i in range(m)]
    a.extend([0 if i==0 else m+i-1 for i in range(H)])
    b=[i//p*p+(i-H)%p for i in f]+[0]*H
    if H and 0 in f:
        b[f.index(0)]=m+H-1
    S={D[0]}
    pieces=[]
    while len(S)<m:
        S,js=expand(p,f,S)
        pieces.extend(js)
    assert pieces[0]==0
    word='a'*H+''.join('b'+'a'*(H+j) for j in reversed(pieces))
    assert len(word)<=(m+H-1)**2
    S=set(range(m+H))
    for c in word:
        g=a if c=='a' else b
        S={g[i] for i in S}
    assert S=={D[0]}


if __name__=='__main__':
    rng=Random(1701)
    count=0
    for p in (29,31,37,41):
        for r in range(1,(p+1)//2):
            for _ in range(3):
                f,D=sample(p,r,rng)
                for H in (0,1,p//4,p//2,p):
                    replay(p,f,D,H)
                    count+=1
    print('Replays:',count)
    for p in (5,7):
        for r in range(1,(p+1)//2):
            f,D=sample(p,r,rng)
            for mask in range(1,(1<<(2*p))-1):
                expand(p,f,{i for i in range(2*p) if mask>>i&1})
    for t in range(14,300):
        p=2*t+1
        assert sum(min(z,t+1-z) for z in range(1,t+1))==(t+1)**2//4
        assert t+(t+1)**2//4 >= (t+2)**2//4
        for r in range((p-1+3)//4,t+1):
            savings=sum(min(r-1,k) for k in range(p-1))
            savings+=sum(min(r-1,k) for k in range(p))
            assert savings==(r-1)*(2*p-r-1)>=(p+1)**2//4
    print('All mask and accounting checks passed.')
