"""Sufficient tests for two generating reflections in odd degree.

Call certify(offset1, offset2, letters, index=0). Reflections are implicit.
The remaining letters are sequences of images starting at state zero.
Only the selected letter must have two double and two missing outputs.
The last two return fields are surviving vertices and edges. Use refine=False
to inspect the original graph. An inconclusive result is not a counterexample. No external packages.
"""
from collections import Counter, deque
from itertools import combinations
from math import gcd
from random import Random

def primes(n):
    out=[]
    d=3
    while d*d<=n:
        if n%d==0:
            out.append(d)
            while n%d==0: n//=d
        d+=2
    if n>1: out.append(n)
    return out

def grid_label(f,t,m,l,g):
    # On each block, at least one of the generating steps m,l
    # must preserve every label in that block.
    n=len(f)
    for b in range(g):
        row=col=True
        for i in range(b,n,g):
            row=row and (f[i]-f[(i+m)%n])%t==0
            col=col and (f[i]-f[(i+l)%n])%t==0
            if not row and not col: return False
    return True

def long_cycle(V,edges):
    # A cycle of length >=4 containing uv is an edge uv and a
    # path between distinct neighbours of u and v outside {u,v}.
    adj={v:set() for v in V}
    for u,v in edges:
        adj[u].add(v)
        adj[v].add(u)
    for u,v in edges:
        for start in adj[u]-{v}:
            seen={start,u,v}
            todo=[start]
            while todo:
                a=todo.pop()
                if a!=start and a in adj[v]: return True
                for b in adj[a]-seen:
                    todo.append(b)
                    seen.add(b)
    return False

def four_cycle(V,edges):
    # A pair of distinct common neighbours is equivalent to a four-cycle.
    adj={v:set() for v in V}
    for u,v in edges:
        adj[u].add(v)
        adj[v].add(u)
    for u,v in combinations(V,2):
        common=adj[u]&adj[v]
        if len(common)>=2:
            x,y=sorted(common)[:2]
            return (u,x,v,y)
    return None

def refine_two(letters,m,l,V,E):
    # One round of the period-bound refinement. An empty graph
    # returned here certifies synchronization without a separate test.
    n=len(letters[0])
    g=gcd(m,l)
    t=1
    for p in V:
        r=p
        while (m%(r*p)==0 or l%(r*p)==0) and all(grid_label(h,r*p,m,l,g) for h in letters):
            r*=p
        t*=r
    a,b=gcd(t,m),gcd(t,l)
    budget=m+l-g-(a+b-gcd(a,b))+1
    if budget<2: return V,E
    # A reflection acting first permutes grid coordinates; acting
    # last it simply relabels residues. Neither can invalidate a pass.
    for u in letters:
        for v in letters:
            uv=[v[x] for x in u]
            V=[p for p in V if grid_label(uv,p,m,l,g)]
            E=[(p,q) for p,q in E if p in V and q in V and grid_label(uv,p*q,m,l,g)]
            if not V: return [],[]
    return V,E

def sync(letters,n):
    # Pair merging by reverse reachability from diagonals.
    back=[[] for _ in range(n*n)]
    todo=deque(i*n+i for i in range(n))
    visited=set(todo)
    for i,j in combinations(range(n),2):
        for f in letters:
            a,b=sorted((f[i],f[j]))
            back[a*n+b].append(i*n+j)
    while todo:
        for z in back[todo.popleft()]:
            if z not in visited:
                visited.add(z)
                todo.append(z)
    return len(visited)==n*(n+1)//2

def certify(offset1,offset2,letters,index=0,check_sync=True,refine=True):
    f=letters[index]
    n=len(f)
    if n<5 or n%2==0 or gcd(n,offset1-offset2)!=1:
        raise ValueError('need odd n and generating reflections')
    if any(len(h)!=n or any(not isinstance(x,int) or not 0<=x<n for x in h) for h in letters):
        raise ValueError('invalid transition table')
    counts=Counter(f)
    doubles=[i for i in range(n) if counts[i]==2]
    missing=[i for i in range(n) if not counts[i]]
    if len(doubles)!=2 or len(missing)!=2: raise ValueError('need two double outputs')
    x,y=doubles
    z,w=missing
    m,l=gcd(n,x-z,y-w),gcd(n,x-w,y-z)
    g=gcd(m,l)
    if m%l==0 or l%m==0: raise ValueError('comparable periods: use the earlier single-period theorem')
    good=lambda t: (m%t==0 or l%t==0) and all(grid_label(h,t,m,l,g) for h in letters)
    V=[p for p in primes(n) if good(p)]
    E=[(p,q) for p,q in combinations(V,2) if good(p*q)]
    if refine and four_cycle(V,E):
        V,E=refine_two(letters,m,l,V,E)
    if not V: status='certified including synchronization'
    elif four_cycle(V,E): status='inconclusive'
    elif not check_sync: status='conditional on synchronization'
    else:
        refl=[[ (a-i)%n for i in range(n)] for a in (offset1,offset2)]
        status='certified' if sync(refl+list(letters),n) else 'not synchronizing'
    return (status,(m,l),V,E)

def family(g,swap=True):
    f=list(range(15*g))
    f[3*g],f[5*g]=0,8*g
    if swap: f[1],f[2]=2,1
    return f

if __name__=='__main__':
    for g in (3,5,7,9,11,77,1001,17017):
        f=family(g)
        result=certify(0,1,[f])
        print(len(f),result)
        assert not result[2]
        if g<=11:
            assert sync([f,*[[(a-i)%len(f) for i in range(len(f))] for a in (0,1)]],len(f))
    # A nonempty graph: keep residue modulo 7 at the two interchanged states.
    f=family(7,False)
    f[1],f[8]=8,1
    ans=certify(0,1,[f],check_sync=False)
    assert ans[2]==[7] and ans[0]=='conditional on synchronization'
    assert certify(0,1,[f])[0]=="not synchronizing"
    for j in range(5):
        x,y=2+21*j,3+21*j
        f[x],f[y]=f[y],f[x]
    ans=certify(0,1,[f])
    assert ans[0]=="certified" and ans[2]==[7]
    print("nonempty graph",ans)
    # Compare long-cycle detection against a direct permutation test.
    from itertools import permutations
    V=list(range(5))
    pairs=list(combinations(V,2))
    cycles=[{tuple(sorted((z[i-1],z[i]))) for i in range(len(z))}
            for k in (4,5) for z in permutations(V,k)]
    for mask in range(1<<len(pairs)):
        E={e for i,e in enumerate(pairs) if mask>>i&1}
        assert long_cycle(V,E)==any(c<=E for c in cycles)
        assert bool(four_cycle(V,E))==any(len(c)==4 and c<=E for c in cycles)
    rng=Random(744)
    for g in (3,7,77):
        f=family(g)
        histogram=Counter()
        for _ in range(100):
            rng.shuffle(f)
            histogram[certify(0,1,[f],check_sync=False)[0]]+=1
        print('shuffles',g,histogram)

    # Verify the joint-label cancellation argument on all two-matching
    # rectangles after normalizing x=0, for small odd n.
    trials=0
    for n in range(5,62,2):
        for y in range(1,n):
            for z,w in combinations((i for i in range(1,n) if i!=y),2):
                m,l=gcd(n,z,y-w),gcd(n,w,y-z)
                if m%l==0 or l%m==0: continue
                for t in range(1,n+1):
                    if (m*l//gcd(m,l))%t: continue
                    if y%t==0 or (z-w)%t==0:
                        assert y%t==z%t==w%t==0
                    trials+=1
    print('joint reductions',trials)
