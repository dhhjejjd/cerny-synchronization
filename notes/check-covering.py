from math import gcd
from itertools import product
from collections import deque

def spectrum(v):
    n=len(v)
    out=set()
    for d in range(2,n+1):
        if n%d: continue
        w=[sum(v[i::d]) for i in range(d)]
        for r in (3,5):
            if d%r==0:
                m=d//r
                w=[r*w[i]-sum(w[i%m::m]) for i in range(d)]
        if any(w): out.add(d)
    return out

def rect(n,d,z):
    a=[0]*d
    for i,x in [(0,1),(d//3,-1),(d//5,-1),(d//3+d//5,1)]:
        a[(z+i)%d]+=x
    return a*(n//d)

def rank(vectors):
    mod=1009
    basis={}
    for v in vectors:
        v=v[:]
        for j,x in enumerate(v):
            if not x: continue
            if j not in basis:
                inv=pow(x,-1,mod)
                basis[j]=[y*inv%mod for y in v]
                break
            w=basis[j]
            for i in range(j,len(v)):
                v[i]=(v[i]-x*w[i])%mod
    return len(basis)

def merges(letters,n):
    inv=[]
    for f in letters:
        pre=[[] for _ in range(n)]
        for i,x in enumerate(f): pre[x].append(i)
        inv.append(pre)
    seen={(i,i) for i in range(n)}
    todo=deque(seen)
    while todo:
        x,y=todo.popleft()
        for pre in inv:
            for i in pre[x]:
                for j in pre[y]:
                    z=(min(i,j),max(i,j))
                    if z not in seen:
                        seen.add(z)
                        todo.append(z)
    return len(seen)-n

def example(n):
    base=rect(n,15,0)
    h,g=([x+y for x,y in zip(base,rect(n,d,1))] for d in (n,45))
    assert min(h)==min(g)==-1
    assert spectrum(h)=={15,n} and spectrum(g)=={15,45}
    if n==225:
        letters=[[(-x)%n for x in range(n)],[(1-x)%n for x in range(n)]]
        letters.extend([i for i,t in enumerate(v) for _ in range(t+1)] for v in (h,g))
        m=merges(letters,n)
        assert m==n*(n-1)//2
        # Even length K gives K reflected placements at cost K-1.
        k=sum(gcd(i,n)==1 for i in range(n))
        rows=[ [v[(j-x)%n] for x in range(n)] for v in (h,g)
               for j in range(1-k//2,1+k//2)]
        assert rank(rows)==k+8+24
        print('merged pairs',m,'placement rank',k+32)

def repeated():
    rows=[r for r in product((-1,0,1),repeat=5) if sum(r)==0]
    total=boundary=0
    for x,y in product(rows,repeat=2):
        z=tuple(-a-b for a,b in zip(x,y))
        if not any(x+y) or max(map(abs,z))>1: continue
        v=[(x,y,z)[i%3][i%5] for i in range(45)]
        assert spectrum(v)=={15}
        total+=1
        if v.count(1)<9:
            assert v.count(1)==v.count(-1)==6
            assert len({i%3 for i,t in enumerate(v) if t})==2
            assert len({i%5 for i,t in enumerate(v) if t})==2
            boundary+=1
    print('zero-margin arrays',total,'rectangles',boundary)

if __name__=='__main__':
    repeated()
    for i in range(2,5):
        for j in range(2,5): example(3**i*5**j)
    print('nine spectral examples')

