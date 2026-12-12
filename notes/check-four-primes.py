"""Exact finite tests for four-primes.md. Python 3 standard library."""
from itertools import combinations, product
from math import gcd,prod
from collections import Counter

def subsets(seq):
    for k in range(len(seq)+1):
        yield from combinations(seq,k)

def graphs():
    axes=(3,5,7,11)
    stats=Counter()
    for V in subsets(axes):
        for edges in subsets(list(combinations(V,2))):
            E={frozenset(e) for e in edges}
            def edge(x,y): return frozenset((x,y)) in E
            def clique(S): return all(edge(*e) for e in combinations(S,2))
            def good(x,S): return clique([y for y in S if edge(x,y)])
            cycle=len(V)==4 and all(sum(edge(x,y) for y in V)==2 for x in V)
            stats['graphs']+=1
            stats['cycles']+=int(cycle)
            for x,y in combinations(V,2):
                if not edge(x,y):
                    assert cycle or good(x,V) or good(y,V)
                    stats['nonedges']+=1
            if cycle: continue
            S=set(V)
            factors=[]
            while S:
                x=next(x for x in S if good(x,S))
                factors.append((x,prod(y for y in S if edge(x,y))))
                S.remove(x)
            w=[1]
            for x,h in reversed(factors):
                z=[0]*(len(w)+(x-1)*h)
                for i,v in enumerate(w):
                    for j in range(x): z[i+j*h]+=v
                w=z
            assert min(w)>0
            d=0
            for T in subsets(V):
                if clique(T):
                    d+=prod(x-1 for x in T)
                    t=prod(T)
                    assert len({sum(w[i::t]) for i in range(t)})==1
            assert d==len(w)
    print(stats)

def orientations():
    # Constant, row, column. Opposite nonconstant orientations
    # cannot occur on a tested edge.
    allowed=[]
    for a,b,c,d in product(range(3),repeat=4):
        if not {1,2}<={a,b,c,d}: continue
        if any({i,j}=={1,2} for i in (a,b) for j in (c,d)): continue
        allowed.append((a,b,c,d))
        assert (a==b==0 and {c,d}=={1,2}) or (c==d==0 and {a,b}=={1,2})
    print('admissible orientations',allowed)

def witness():
    p,q,r,s=3,5,7,11
    n=p*q*r*s
    m,l=p*r*s,q*r*s
    f=[{m:0,l:m+l,1:2,2:1}.get(x,x) for x in range(n)]
    assert gcd(m,l)==77 and len(set(f))==n-2
    assert all(f[1]%t!=f[1+t]%t for t in (m,l))
    counts=Counter(y%(p*q) for y in f)
    assert counts[0]-counts[2]==1
    def bit(x):
        a,b,c,d=[1 if x%t==0 else -1 for t in (p,q,r,s)]
        return (2+(a+b)*c+(a-b)*d)//4
    S=[bit(x) for x in range(n)]
    assert set(S)=={0,1}
    # A mixed finite difference is nonzero iff some Fourier order
    # contains both primes. All products below are squarefree.
    edges=[]
    for i,j in combinations((p,q,r,s),2):
        u,v=n//i,n//j
        if any(S[x]+S[(x+u+v)%n]!=S[(x+u)%n]+S[(x+v)%n] for x in range(n)):
            edges.append(i*j)
    assert edges==[21,33,35,55]
    print('target',sum(S),'edges',edges,'joint counts',sorted(counts.items()))
    # Check the departure of a translated column from the grid.
    def inside(C):
        return all(C[x]+C[(x+m+l)%n]==C[(x+m)%n]+C[(x+l)%n] for x in range(n))
    assert inside(S)
    assert any(not inside([S[(y+j)%n] for y in f]) for j in range(n))
    for budget in range(31):
        for i in range(-budget,budget+1):
            for j in {budget-abs(i),abs(i)-budget}:
                gain=sum(S[(f[(y+i)%n]+j)%n] for y in f)-sum(S)
                if gain>0:
                    print('rotation offsets',i,j,'length',2+2*budget,'gain',gain)
                    return
    raise AssertionError('no short witness')

if __name__=='__main__':
    graphs()
    orientations()
    witness()

