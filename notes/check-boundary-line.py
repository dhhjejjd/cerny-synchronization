from itertools import combinations, product
from math import prod, gcd

def check(shape, exhaustive=True):
    p,*rest=shape
    lines=list(product(*(range(r) for r in rest)))
    D=prod(r-1 for r in rest)
    kernel=[[prod((r-1 if a==b else -1)
                  for r,a,b in zip(rest,x,y)) for y in lines] for x in lines]
    grid=list(product(range(len(lines)),range(p)))
    # Translate one marked point to the origin.
    if exhaustive:
        samples=(((0,0),)+s for s in combinations(grid[1:],p-1))
    else:
        samples=([(0,i) for i in range(t)]+[(j+1,(j+b)%p)
                 for j in range(p-t)] for t in range(1,p) for b in range(p))
    count=0
    for S in samples:
        groups={}
        for i,a in S:
            groups.setdefault(i,set()).add(a)
        m=max(map(len,groups.values()))
        if m==p:
            continue
        # Common scale 4(p-1).
        weights={}
        for i,A in groups.items():
            t=len(A)
            c=4*(p-1)
            if 2*m>p and t!=m:
                c=5 if m==p-1 else 2*(p-1)
            weights[i]=[c*((p if a in A else 0)-t) for a in range(p)]
        def value(i,a):
            return sum(kernel[i][j]*w[a] for j,w in weights.items())
        lo=min(value(*x) for x in S)
        hi=max(value(*x) for x in grid if x not in S)
        assert lo>max(0,hi),(shape,S,lo,hi)
        count+=1
    print(shape,count)

def folds(n,plus,minus):
    v=[int(i in plus)-int(i in minus) for i in range(n)]
    assert sum(v)==0
    J=set()
    for d in range(2,n+1):
        if n%d: continue
        u=[sum(v[i::d]) for i in range(d)]
        primes=[r for r in (3,5,7) if d%r==0]
        w=u[:]
        for r in primes:
            w=[r*w[i]-sum(w[i%(d//r)::d//r]) for i in range(d)]
        if any(w): J.add(d)
        assert any(w)==any(u)
    assert all(b in J for a in J for b in range(a,n+1,a) if n%b==0)
    print(n,sorted(J))

if __name__=='__main__':
    check((3,5,7))
    check((5,7))
    check((7,11,13),False)
    check((11,13,17),False)
    folds(105,{0,3,6},{1,4,7})
    folds(315,{0,1,2},{3,4,5})
