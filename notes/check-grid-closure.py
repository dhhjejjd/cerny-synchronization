"""Exact finite checks for grid-closure.md. Python 3.10+, assertions on."""
from itertools import combinations,product
from collections import deque
from math import gcd,lcm,prod

def divs(n):
    return [i for i in range(1,n+1) if n%i==0]

def graphs(primes,heights):
    # All downward edge patterns on the given chains.
    verts=[p**i for p,h in zip(primes,heights) for i in range(1,h+1)]
    pairs=list(combinations(verts,2))
    cross=[(x,y) for x,y in pairs if gcd(x,y)==1]
    for mask in range(1<<len(cross)):
        edges={frozenset(e) for i,e in enumerate(cross) if mask>>i&1}
        edges.update(frozenset(e) for e in pairs if gcd(*e)>1)
        def clique(V):
            return all(frozenset(e) in edges for e in combinations(V,2))
        if not all(clique([z for z in verts if x%z==0 or y%z==0]) for x,y in edges):
            continue
        def solve(V):
            if not V:
                return [1]
            for x in V:
                N=[y for y in V if x!=y and clique([x,y])]
                if not any(y%x==0 for y in N) and clique(N):
                    break
            else:
                raise AssertionError(V)
            coeff=solve([y for y in V if y!=x])
            e=lcm(*N)
            s=min(d for d in divs(x) if d>1)
            assert e*s==lcm(x,e)
            out=[0]*(len(coeff)+e*(s-1))
            for i,a in enumerate(coeff):
                for j in range(s):
                    out[i+j*e]+=a
            return out
        c=solve(verts)
        admitted=[d for d in divs(lcm(*verts)) if clique([x for x in verts if d%x==0])]
        assert min(c)>0
        assert len(c)==sum(sum(gcd(j,d)==1 for j in range(d)) for d in admitted)
        for d in admitted[1:]:
            assert len({sum(c[i::d]) for i in range(d)})==1
        yield 1

def example(n,periods):
    # Each negative coefficient is mapped to a different positive one.
    h=[0]*n
    for bits in product(range(2),repeat=len(periods)):
        h[sum(x*b for x,b in zip(periods,bits))%n]+=(-1)**sum(bits)
    assert max(h)==1 and min(h)==-1
    f=list(range(n))
    pos=[i for i,v in enumerate(h) if v>0]
    if n==105: pos[0],pos[1]=pos[1],pos[0]
    if n==225: pos[1],pos[2]=pos[2],pos[1]
    for x,y in zip([i for i,v in enumerate(h) if v<0],pos):
        f[x]=y
    assert [f.count(i)-1 for i in range(n)]==h
    energy={}
    for d in divs(n):
        energy[d]=d*sum(sum(h[i::d])**2 for i in range(d))-sum(v for e,v in energy.items() if d%e==0)
    active={d for d in energy if energy[d]}
    assert active=={d for d in divs(n) if all(m%d for m in periods)}
    A=[[(-x)%n for x in range(n)],[(1-x)%n for x in range(n)],f]
    if n==15: A.append([1,0]+list(range(2,n)))
    rev=[[] for _ in range(n*n)]
    for i,j in combinations(range(n),2):
        for a in A:
            x,y=sorted((a[i],a[j]))
            rev[x*n+y].append(i*n+j)
    def bfs(rev,starts):
        D=dict.fromkeys(starts,0)
        Q=deque(D)
        while Q:
            j=Q.popleft()
            for i in rev[j]:
                if i not in D:
                    D[i]=D[j]+1
                    Q.append(i)
        return D
    dist=bfs(rev,[i*(n+1) for i in range(n)])
    assert len(dist)==n*(n+1)//2
    print(n,'rank',len(set(f)),'active',sorted(active),'pair maximum',max(dist.values()))
    if n==15:
        rev=[[] for _ in range(1<<n)]
        for S in range(1<<n):
            for a in A:
                rev[sum(1<<i for i,x in enumerate(a) if S>>x&1)].append(S)
        mx=[]
        for k in range(1,n):
            D=bfs(rev,[S for S in range(1<<n) if S.bit_count()>k])
            mx.append(max(D[S] for S in range(1<<n) if S.bit_count()==k))
        print('expansion by size',mx)
        assert max(mx)<=n

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    print('graphs',sum(sum(graphs((3,5,7),h)) for h in product(range(3),repeat=3)))
    example(15,[3,5])
    example(105,[3,5,7])
    example(225,[9,15,25])
