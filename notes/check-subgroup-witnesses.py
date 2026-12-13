"""Finite checks for subgroup-witnesses.md, Python 3.10+ with assertions."""
from math import gcd


def family(k):
    m = 2*k+1
    n = 2*m
    Q = list(range(n))
    A = [(m-x)%n for x in Q]
    B = [(m+1-x)%n for x in Q]
    f = Q.copy()
    f[m] = 0
    f[k],f[k+1] = k+1,k
    def push(v,a):
        w = [0]*n
        for i,j in enumerate(a):
            w[j] += v[i]
        return w
    def imbalance(word):
        v = [1]*n
        for a in word:
            v = push(v,a)
        return [x-1 for x in v]
    g = [B,A]*(k-1)+[B]
    h1,h2 = imbalance([f]+g+[f]),imbalance([f,A])
    assert [x+y for x,y in zip(h1,h2)] == [
        int(i==m+k)-int(i==k+1) for i in Q]
    # All words of length below m, merging equal output count vectors.
    seen = {tuple([1]*n)}
    layer = seen
    for _ in range(1,m):
        layer = {tuple(push(v,a)) for v in layer for a in (A,B,f)}-seen
        assert all(all(v[i]+v[i+m]==2 for i in range(m)) for v in layer)
        seen = seen | layer
    return len(seen)


def check_split(n,r):
    # n-g consecutive starts connect all fibres, for every interval.
    g = gcd(n,r)
    for start in range(n):
        edges = [((start+i)%n,(start+i+r)%n) for i in range(n-g)]
        adj = [[] for _ in range(n)]
        for x,y in edges:
            adj[x].append(y)
            adj[y].append(x)
        for x in range(g):
            seen = {x}
            todo = [x]
            while todo:
                for y in adj[todo.pop()]:
                    if y not in seen:
                        seen.add(y)
                        todo.append(y)
            assert seen==set(range(x,n,g))


def check_mass(N):
    # Two partial cosets can be packed into at most one partial coset.
    def cost(x):
        return x*(N-x)
    for x in range(N+1):
        for y in range(N+1):
            assert cost(x)+cost(y)>=cost((x+y)%N)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    for k in range(1,9):
        print('degree, first generating cost, earlier count vectors',
              4*k+2,2*k+1,family(k))
    for n in range(3,51):
        for r in range(1,n):
            check_split(n,r)
    for N in range(2,201):
        check_mass(N)
    print('split and mass checks passed')
