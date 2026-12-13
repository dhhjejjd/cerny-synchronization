"""Finite checks for flexible-core.md. Python 3.10+, assertions on."""
from itertools import product,combinations
from collections import deque

def C(m,t):
    j=min(m,t)
    return j*m-j*(j-1)//2

def check(k,m):
    n=k+m
    H=tuple(range(k))
    Q=tuple(range(n))
    def apply(X,a): return tuple(a[x] for x in X)
    cycle=tuple((x+1)%k if x<k else x for x in Q)
    # All outsiders travel together down a chain; exit label h is selectable.
    B=[H+(h,)+tuple(range(k,n-1)) for h in H]
    def mixed(X): return min(X)<k<=max(X)
    def test(a):
        A=B+[cycle,a]
        seen={H}
        todo=deque([(H,0)])
        while todo:
            X,d=todo.popleft()
            if mixed(X): break
            for f in A:
                Y=apply(X,f)
                if Y not in seen:
                    todo.append((Y,d+1))
                    seen.add(Y)
        else:
            return None
        assert d<=n-2
        seen={X}
        todo=deque([(X,0)])
        while todo:
            Y,l=todo.popleft()
            if max(Y)<k and len(set(Y))<k: break
            for f in B:
                Z=apply(Y,f)
                if Z not in seen:
                    todo.append((Z,l+1))
                    seen.add(Z)
        else:
            raise AssertionError(X)
        assert l<=C(m,k-1)
        for mask in range(1,2**k-1):
            assert max(sum(mask>>((y+j)%k)&1 for y in Y)
                       for j in H)>mask.bit_count()
        D={Q:0}
        todo=deque([Q])
        while todo:
            X=todo.popleft()
            if len(X)==1: break
            for f in A:
                Y=tuple(sorted(set(apply(X,f))))
                if Y not in D:
                    D[Y]=D[X]+1
                    todo.append(Y)
        assert len(X)==1 and D[X]<=C(m,m)+(k-1)*(d+l+k-1)
        return d,l,D[X]
    res=[z for a in product(Q,repeat=n) if (z:=test(a)) is not None]
    print(k,m,len(res),[max(row[i] for row in res) for i in range(3)])

if __name__=='__main__':
    if not __debug__: raise RuntimeError('enable assertions')
    for k,m in [(2,2),(3,2),(5,1)]: check(k,m)
    for k in range(2,301):
        m=2*(k-1)*(k-2)+2
        n=m+k
        assert C(m,m)+(k-1)*(n-2+C(m,k-1)+k-1)<=(n-1)**2
    # composite obstruction: duplicate even labels, missing odd labels
    assert all(sum(((y+j)%4)<2 for y in (0,0,2,2))==2 for j in range(4))
def traps(k,m):
    # k exit letters, m-1 private traps and a hub. Each exit is mandatory.
    n=k+m
    hub=n-1
    Q=tuple(range(n))
    B=[tuple(x if x<k else (i if x==hub else
             (hub if (x-k)%k==i else x)) for x in Q) for i in range(k)]
    for i in range(k):
        assert all(b[k+i]==k+i for j,b in enumerate(B) if j!=i)
        assert B[i][hub]==i
    for x in range(k,hub):
        assert B[(x-k)%k][x]==hub
    a=tuple(k if x==0 else (x if x<k else (x+1)%n) for x in Q)
    f=[B[1][B[0][a[x]]] for x in range(k)]
    assert f==[1]+list(range(1,k))
    for mask in range(1,2**k-1):
        assert max(sum(mask>>((y+j)%k)&1 for y in f)
                   for j in range(k))>mask.bit_count()
    assert C(m,m)+(k-1)*(3+k-1)<=(n-1)**2

if __name__=='__main__':
    for k in range(2,12):
        for m in range(k+1,k+10): traps(k,m)
    print('trap family passed')
