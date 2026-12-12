"""Binary independent representatives and graph checks. Python 3, no -O."""
from pathlib import Path
from itertools import combinations, product, islice
import random
import runpy

old = runpy.run_path(str(Path(__file__).with_name("check-tight-pairs.py")))
distances, cuts, shortest = (old[k] for k in ("distances","cuts","shortest"))

def basis(sol):
    # Each pivot stores its expression in the input list.
    piv = {}
    for i,v in enumerate(sol):
        v,c = reduce_by(piv,v,1<<i)
        assert v
        piv[v.bit_length()-1] = v,c
    return piv

def reduce_by(piv,v,c=0):
    while v:
        j = v.bit_length()-1
        if j not in piv:
            break
        u,b = piv[j]
        v ^= u
        c ^= b
    return v,c

def representatives(groups):
    sol = []
    exchanges = 0
    for start in range(len(groups)):
        piv = basis(sol)
        todo = [start]
        parent = {start:None}
        def find():
            for i in todo:
                for v in groups[i]:
                    u,c = reduce_by(piv,v)
                    if u:
                        return i,v
                    while c:
                        j = (c & -c).bit_length()-1
                        c ^= 1<<j
                        if j not in parent:
                            parent[j] = i,v
                            todo.append(j)
            raise AssertionError("no augmentation")
        pair = find()
        sol.append(0)
        while pair is not None:
            i,v = pair
            exchanges += int(i!=start)
            sol[i] = v
            pair = parent[i]
    assert all(v in g for v,g in zip(sol,groups))
    assert len(basis(sol)) == len(groups)
    return exchanges

def test(n,fs,w,d):
    P,T = cuts(n,fs,w)
    groups,edges = [],[]
    for i in range(1,len(w)):
        S = sorted(set(P[i]))
        pair = next((p for p in combinations(S,2) if d[p]==len(w)-i),None)
        if pair is None:
            assert not edges
            continue
        x,y = pair
        t = T[i]
        assert t[x]==t[y] and all(t[u]!=t[v] for u,v in edges)
        edges.append(pair)
        # Full zero-diagonal matrices, flattened into binary integers.
        g = []
        for a in sorted(set(t)-{t[x]}):
            mask = sum(1<<z for z in range(n) if t[z]==a)
            g.append((mask<<(n*x)) | (mask<<(n*y)))
        assert g
        groups.append(g)
    return len(groups),representatives(groups)

def graph_check(n):
    edges = list(combinations(range(n),2))
    Q = set(range(n))
    count = 0
    def connected(U):
        seen = {min(U)}
        while True:
            nxt = seen.union(*(adj[x]&U for x in seen))
            if seen==nxt:
                return seen==U
            seen = nxt
    for bits in range(1<<len(edges)):
        if bits.bit_count()*2<3*n:
            continue
        adj = [set() for _ in Q]
        E = [e for i,e in enumerate(edges) if bits>>i&1]
        for x,y in E:
            adj[x].add(y)
            adj[y].add(x)
        if min(map(len,adj))<3 or not all(connected(Q-{x}) for x in Q):
            continue
        safe = [(x,y) for x,y in E if connected(Q-{x,y})]
        assert any(sum(x in U and y in U for x,y in safe)>len(U)
                   for k in range(n,3,-1) for s in combinations(Q,k)
                   for U in [set(s)])
        count += 1
    return count

if __name__=="__main__":
    # Two cuts allow a singleton alternative, the last forces pivot 3.
    # The first two choices at 3 close a triangle with the last.
    # Put the forced cut last in the search order (independent of time).
    def edge(x,y,b):
        return (1<<(4*x+b)) | (1<<(4*y+b))
    assert representatives([[edge(1,2,3),edge(1,2,0)],
                            [edge(0,2,3),edge(0,2,1)],
                            [edge(0,1,3)]])==1
    for n in range(4,7):
        print(n,"graphs",graph_check(n))
    rng = random.Random(732)
    for n in (2,3,4,6,7,8,9,10):
        inputs = (combinations(product(range(n),repeat=n),2) if n<=4
                  else old["lib"]["samples"](n,rng))
        count = total = changes = 0
        for fs in inputs:
            d = None
            for w in islice(shortest(n,fs),None if n<=4 else 2):
                if d is None:
                    d = distances(n,fs)
                size,ex = test(n,fs,w,d)
                count += 1
                total += size
                changes += ex
        print(n,count,"words",total,"tight cuts",changes,"exchanges",flush=True)
    for n in range(3,21):
        fs = (tuple((i+1)%n for i in range(n)),tuple(range(n-1))+(0,))
        w = (1,)+((0,)*(n-1)+(1,))*(n-2)
        assert test(n,fs,w,distances(n,fs))[0]==n*(n-1)//2
    print("classical 3..20 passed")
