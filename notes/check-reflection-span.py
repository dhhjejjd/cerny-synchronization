"""Exact regression for reflection-span.md. Python 3, standard library."""
from collections import deque
from fractions import Fraction
from itertools import product
from math import gcd

def check(n, maps, coeff, m, label=None):
    Q = range(n)
    letters = [[(-x)%n for x in Q], [(1-x)%n for x in Q]] + maps
    hs = [[f.count(i)-1 for i in Q] for f in maps]
    b = [sum(a*h[i] for a,h in zip(coeff,hs)) for i in Q]
    assert n % m == 0 and 0 < m < n
    assert all(sum(b[i::m]) == 0 for i in range(m))
    # Gaussian elimination on the rational cyclic span.
    def rank(v):
        basis = {}
        for j in Q:
            row = list(map(Fraction,v[j:]+v[:j]))
            for i in Q:
                if not row[i]: continue
                if i not in basis:
                    basis[i] = [x/row[i] for x in row]
                    break
                row = [x-row[i]*y for x,y in zip(row,basis[i])]
        return len(basis)
    assert rank(b)==n-m
    if label=='difference':
        for h in hs[:2]:
            d=n-rank(h)
            assert n%d or any(sum(h[i::d]) for i in range(d))
    inv=[]
    for f in letters:
        bits=[0]*n
        for x,y in enumerate(f): bits[y]|=1<<x
        tab=[0]
        for bit in bits: tab += [z|bit for z in tab]
        inv.append(tab)
    full=(1<<n)-1
    # Reverse subset BFS from all singletons.
    dist={1<<i:0 for i in Q}
    todo=deque(dist)
    while todo and full not in dist:
        s=todo.popleft()
        for tab in inv:
            v=tab[s]
            if v not in dist:
                dist[v]=dist[s]+1
                todo.append(v)
    if full not in dist:
        assert label is None
        return 0,0
    assert dist[full]<=(n-1)**2
    worst=0
    for s in range(1,full):
        size=s.bit_count()
        seen={s}
        todo=deque([(s,0)])
        while todo:
            u,k=todo.popleft()
            if u.bit_count()>size: break
            for tab in inv:
                v=tab[u]
                if v not in seen:
                    seen.add(v)
                    todo.append((v,k+1))
        assert u.bit_count()>size and k<=n,(n,s,k)
        worst=max(worst,k)
    if label:
        print(label, 'degree',n,'threshold',dist[full],'max expansion',worst)
    return 1,full-1

def change(n, edits):
    return [edits.get(i,i) for i in range(n)]

if __name__=='__main__':
    counts=[]
    for f in product(range(5),repeat=5):
        if len(set(f))==4:
            a,b=[i for i in range(5) if f.count(i)!=1]
            counts.append(check(5,[f],[1],gcd(5,a-b)))
    swap={0:1,1:0}
    counts.append(check(12,[change(12,z) for z in
        ({3:0,4:1},{3:6,4:1},swap)],[1,-1,0],6,'difference'))
    counts.append(check(12,[change(12,z) for z in
        ({6:0},{1:0,7:6},{0:1,1:0,6:7,7:6})],[1,0,0],6,'quotient'))
    counts.append(check(18,[change(18,z) for z in
        ({3:0,6:0,9:0},swap)],[1,0],3,'one collision output'))
    print('Automata and targets:',tuple(map(sum,zip(*counts))))
