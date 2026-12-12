"""Reproducible finite checks for shortest-cuts.md. Python 3 standard library.
A full modular rank is an exact witness in characteristic zero.
A failed draw alone would prove nothing.
"""
from itertools import combinations,product,islice
from collections import deque
from math import isqrt
import random,sys

PRIME=1000003
assert all(PRIME%k for k in range(2,isqrt(PRIME)+1))

def compose(f,g):
    return tuple(g[x] for x in f)

def cuts(n,letters,word):
    P=[tuple(range(n))]
    T=P[:]
    for i in word: P.append(compose(P[-1],letters[i]))
    for i in word[::-1]: T.append(compose(letters[i],T[-1]))
    T.reverse()
    assert len(set(P[-1]))==1
    return P,T

def shortest(n,letters):
    Q=tuple(range(n))
    queue=deque([(Q,())])
    seen={Q:0}
    best=None
    while queue:
        S,w=queue.popleft()
        if best is not None and len(w)>best: break
        if len(S)==1:
            best=len(w)
            yield w
        elif best is None:
            for i,f in enumerate(letters):
                R=tuple(sorted({f[x] for x in S}))
                if seen.setdefault(R,len(w)+1)==len(w)+1:
                    queue.append((R,w+(i,)))

def rank(rows):
    basis={}
    for row in rows:
        a=[x%PRIME for x in row]
        for i in range(len(a)):
            c=a[i]
            if c==0: continue
            if i not in basis:
                z=pow(c,-1,PRIME)
                basis[i]=[x*z%PRIME for x in a]
                break
            a=[(x-c*y)%PRIME for x,y in zip(a,basis[i])]
    return len(basis)

def check_word(n,letters,word):
    P,T=cuts(n,letters,word)
    for offset in (0,1):
        for seed in range(1,5):
            rng=random.Random(seed)
            rows=[]
            for i in range(1-offset,len(word)):
                x=[0]*n
                t=T[i+offset]
                y=[rng.randrange(PRIME) for _ in range(n)]
                for s in sorted(set(P[i])):
                    v=rng.randrange(PRIME)
                    x[s]+=v
                    x[P[i][-1]]-=v
                rows.append([a*(y[t[j]]-y[t[-1]]) for a in x[:-1] for j in range(n-1)])
            if rank(rows)==len(rows): break
        else: raise AssertionError(('needs exact analysis',n,letters,word,offset))

def debruijn(k):
    a=[0]*(k+1)
    out=[]
    def visit(t,p):
        if t>k:
            if k%p==0: out.extend(a[1:p+1])
            return
        a[t]=a[t-p]
        visit(t+1,p)
        if a[t]==0:
            a[t]=1
            visit(t+1,t)
    visit(1,1)
    return out

def obstruction(k):
    n=2*k
    Q=range(n)
    delta=debruijn(k-1)
    bits=[0]
    for d in delta+delta[:k-2]: bits.append(bits[-1]^d)
    assert bits[:k]==[0]*k and len(bits)==2**(k-1)+k-1
    start=tuple(2*((i//2+i%2)%k) for i in Q)
    rot=tuple(2*((i//2-1)%k)+i%2 for i in Q)
    flip=tuple(y^int(y//2==k-1) for y in rot)
    last=tuple(int((i%2)!=int(i//2==0)) for i in Q)
    fs=(start,rot,flip,last)
    seq=bits
    middle=tuple(1+(bits[j]^seq[j+k]) for j in range(2**(k-1)-1))
    word=(0,)+middle+(3,)
    P,T=cuts(n,fs,word)
    for i in range(1,len(word)):
        S={2*j+seq[i-1+j] for j in range(k)}
        assert set(P[i])==S=={x for x in Q if T[i][x]==0}
    for i,j in combinations(range(len(word)+1),2):
        assert len({T[j][x] for x in P[i]})>=2
    def columns():
        for i in range(1,len(word)):
            for x in sorted(set(P[i])-{P[i][0]}):
                yield [(int(a==x)-int(a==P[i][0]))*(T[i][b]-T[i][-1])
                       for a in range(n-1) for b in range(n-1)]
    r=rank(columns())
    assert r<=k*(2*k-1)-1
    shortest_word=next(shortest(n,fs))
    assert len(shortest_word)==4
    assert len(set(cuts(n,fs,(3,0,2,0))[0][-1]))==1
    print('family',k,'length',len(word),'rank',r,'true threshold',len(shortest_word),shortest_word)

def cerny(n):
    fs=(tuple((i+1)%n for i in range(n)),tuple(range(n-1))+(0,))
    w=(1,)+((0,)*(n-1)+(1,))*(n-2)
    check_word(n,fs,w)
    P,T=cuts(n,fs,w)
    # The common first kernel and final image bound both spans.
    for maps in (P[:-1],T[1:]):
        vectors=[[int(f[j]==i)-int(f[-1]==i) for i in range(n-1) for j in range(n-1)] for f in maps]
        assert rank(vectors)==1+(n-1)*(n-2)
    rows=[]
    for i in range(1,len(w)):
        S=set(P[i])
        s=next(j for j in S if (j-1)%n not in S)
        b=(s+len(S))%n
        assert {j for j in range(n) if T[i][j]==T[i][s]}==S
        assert T[i].count(T[i][b])==1
        rows.append([(int(x==s)-int(x==(s+1)%n))*(int(y==b)-int(n-1==b))
                     for x in range(n-1) for y in range(n-1)])
    assert rank(rows)==n*(n-2)

def samples(n,rng):
    for _ in range(3000):
        a=list(range(n));rng.shuffle(a)
        b=list(range(n));rng.shuffle(b)
        for _ in range(rng.randrange(1,4)): b[rng.randrange(n)]=rng.randrange(n)
        yield a,b

if __name__=='__main__':
    for k in range(3,9): obstruction(k)
    for n in range(3,14): cerny(n)
    print('Cerny 3..13 verified',flush=True)
    rng=random.Random(732)
    for n in range(2,10):
        if n>4 and '--sample' not in sys.argv: break
        seq=combinations(product(range(n),repeat=n),2) if n<=4 else samples(n,rng)
        total=machines=0
        for fs in seq:
            for i,w in enumerate(islice(shortest(n,fs),None if n<=4 else 2)):
                machines+=int(i==0)
                total+=1
                check_word(n,fs,w)
        print(n,'synchronizing inputs',machines,'shortest words',total,flush=True)



