"""Check endpoint replacements using exact integer pivots and binary rank."""
from itertools import product, combinations
from pathlib import Path
import runpy
lib=runpy.run_path(str(Path(__file__).with_name("check-multi-reserve.py")))
rank,distances,cuts=(lib[k] for k in ("rank","distances","cuts"))

def arcs(n):
    return [(s,d) for d in range(1,n-1) for s in range(n)]

def rectangle(n,s,d):
    # Coefficients in the adjacent-edge, omitted-point basis.
    return {((s+i)%n,j-i-1) for i in range(d) for j in range(d+1,n)}

def determinant(A):
    # Fraction-free Gaussian elimination (Bareiss).
    n=len(A)
    prev=sign=1
    for i in range(n):
        p=next((j for j in range(i,n) if A[j][i]),None)
        if p is None:return 0
        if p!=i:
            A[i],A[p]=A[p],A[i]
            sign=-sign
        pivot=A[i][i]
        for j in range(i+1,n):
            for k in range(i+1,n):
                u=pivot*A[j][k]-A[j][i]*A[i][k]
                assert u%prev==0
                A[j][k]=u//prev
        prev=pivot
    return sign*prev

def check(n,F):
    order=sorted(F)
    raw=[]
    diff=[]
    for s,d in order:
        R=rectangle(n,s,d)
        raw.append([int(e in R) for e in order])
        row=[]
        for a,r in order:
            t=(a+r)%n
            v=int((a,r) in R)-int((a,r-1) in R)
            assert v==int((s+d)%n==t and d>=r)-int(s==(t+1)%n and d>=n-r)
            row.append(v)
        diff.append(row)
    # For d <= n/2 the kernel is counted by cycles of the diameter shift.
    ends={(s+d)%n for s,d in F if 2*d==n}
    cycles=0
    while ends:
        y=min(ends)
        orbit={y}
        x=(y+n//2+1)%n
        while x!=y:
            orbit.add(x)
            x=(x+n//2+1)%n
        cycles+=int(orbit<=ends)
        ends-=orbit
    assert rank(sum(v<<k for k,v in enumerate(row)) for row in raw)==len(order)-cycles
    assert determinant(raw)==determinant(diff)==int(cycles==0)
    return int(cycles>0)

def local_dual(n):
    # Coordinates (edge start, exterior column) in a four-state run.
    weights={(0,2):1,(0,3):-1,(1,3):1,(1,0):-1,(2,0):1,(2,1):-1}
    for s,d in arcs(n):
        S={(s+j)%n for j in range(d+1)}
        if 2*d<=n:
            assert sum(v for (a,b),v in weights.items()
                       if (a-s)%n<d and b not in S)==0
        if len(S&set(range(4))) in (0,4):
            assert not any((a-s)%n<d and b not in S for a,b in weights)

def arrays(n):
    h=n//2
    # Triangle basis on the first h indices of the longest allowed run.
    for i,j in combinations(range(h-1),2):
        weights={}
        for x,y,w in [(i,j,1),(j,h-1,1),(i,h-1,-1)]:
            weights[x,y+1]=w
            weights[y,x]=-w
        assert all(sum(v for (a,b),v in weights.items() if a==s)==0 for s in range(h))
        for a,b in weights:
            for s,d in [(a,(b-a)%n),(b,(a-b)%n+1)]:
                if 2<=d<=h:
                    assert weights.get((s,(s+d)%n),0)+weights.get(((s+d-1)%n,s),0)==0

def classical(n):
    fs=(tuple(range(1,n))+(0,),tuple(range(n-1))+(0,))
    w=(1,)+((0,)*(n-1)+(1,))*(n-2)
    P,T=cuts(n,fs,w)
    D=distances(n,fs)
    for (x,y),v in D.items():
        assert v==min(n*(y-x)-x,n*(n-y+x)-y)
    M,G=lib["data"](n,fs,w,D)
    fixed=[]
    free=[]
    for i in range(1,len(w)):
        s=(i-1)%n
        d=n-2-(i-1)//n
        S={(s+j)%n for j in range(d+1)}
        assert S==set(P[i])
        assert all(T[i].count(T[i][z])==1 for z in range(n) if z not in S)
        hard=[(x,y) for x,y in combinations(sorted(S),2) if D[x,y]==len(w)-i]
        if 2*d<n or (2*d==n and s>=d):
            assert hard==[tuple(sorted((s,(s+d)%n)))]
            mask=sum(1<<z for z in range(n) if z not in S)
            fixed.append((mask<<(s*n))^(mask<<(((s+d)%n)*n)))
        else:
            assert not hard
            b=(s+d+1)%n
            free.append((1<<(s*n+b))^(1<<(((s+1)%n)*n+b)))
    assert fixed==M and len(free)==len(G)
    assert rank(fixed+free)==n*(n-2)
    assert len(fixed)==n*(n-1)//2
    if n<=10:
        assert determinant([[int(e in rectangle(n,*a)) for e in arcs(n)] if
            2*a[1]<n or (2*a[1]==n and a[0]>=a[1]) else
            [int(e==a) for e in arcs(n)] for a in arcs(n)])==1

if __name__=="__main__":
    for n in range(3,8):
        count=bad=0
        for sizes in product(range(n//2+1),repeat=n):
            F={(s,d) for s,k in enumerate(sizes) for d in range(1,k+1)}
            bad+=check(n,F)
            count+=1
        print(n,count,bad,flush=True)
    for n in range(3,41):
        classical(n)
        if n>=6:
            local_dual(n)
            arrays(n)
    print("classical 3..40 passed")
