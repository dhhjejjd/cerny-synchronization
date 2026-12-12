"""Run with Python 3 without -O. Uses adjacent forest and BFS helpers."""
from itertools import combinations, product, permutations
from pathlib import Path
import runpy
f = runpy.run_path(str(Path(__file__).with_name("check-forest-cuts.py")))

def peel(n, D):
    # Each cut has just one exterior fibre. Test a single pivot
    # by making that fibre a singleton in the local forest problem.
    assert all(len(B)==1 for S,B in D)
    order = []
    left = list(range(n))
    while left:
        for b in left:
            local = [(S,[[b]]) for S,B in D if b in B[0]]
            if f["augment"](n,local,range(n)) is not None:
                break
        else:
            return None
        order.append(b)
        left.remove(b)
        D = [(S,B) for S,B in D if b not in B[0]]
    return order

def check_order(n,D,order):
    cert = f["augment"](n,D,order)
    assert cert is not None
    f["check"](n,D,cert,order)

def family(m):
    n = m+1
    d = m
    a = tuple(range(1,m))+(0,d)
    b = (d,)+tuple(range(1,m))+(d,)
    c = (d,)+(m-1,)*(m-1)+(d,)
    h = tuple(range(m))+(0,)
    fs = (a,b,c,h)
    w = ((1,)+(0,)*(m-1))*(m-1)+(2,)
    assert len(next(f["shortest"](n,fs)))==3
    D = f["data"](n,fs,w)
    assert peel(n,D) is None
    if m<=5:
        assert all(f["augment"](n,D,p) is None for p in permutations(range(n)))
    rows = []
    for i,(S,B) in enumerate(D):
        r,t = divmod(i,m)
        x = (t+1)%m
        E = {(t-j)%m for j in range(r+1)}
        assert len(B)==1 and set(B[0])==E==set(range(n))-set(S)
        assert x in S and d in S
        # Coordinates on V in the basis e_j-e_d.
        rows.append([int(u==x and v in E) for u in range(m) for v in range(m)])
    assert f["rank"](rows)==m*(m-1)
    P,T = f["cuts"](n,fs,w)
    for i,j in combinations(range(len(w)+1),2):
        assert len({T[j][x] for x in P[i]})>1
    print(n,len(w),len(rows),"independent, no order")

def binary(n):
    count = 0
    for fs in combinations(product(range(n),repeat=n),2):
        for w in f["shortest"](n,fs):
            D = [(S,B) for S,B in f["data"](n,fs,w) if len(B)==1]
            order = peel(n,D)
            if order is not None:
                check_order(n,D,order)
            else:
                assert not any(f["augment"](n,D,p) is not None
                               for p in permutations(range(n)))
            assert order is not None
            pairs = [(S,B) for S,B in D if len(S)==2]
            if pairs:
                # First take any vertex on the opposite side incident
                # to an earlier edge, trying each exterior vertex.
                assert len(pairs)<=n
                assert any(f["augment"](n,pairs,[x]+[y for y in range(n) if y!=x])
                           is not None for x in pairs[-1][1][0])
            count += 1
    print(n,count,"words")

if __name__=="__main__":
    for m in range(3,16):
        family(m)
    for n in range(2,5):
        binary(n)
