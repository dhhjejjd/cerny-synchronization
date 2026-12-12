"""Run from the repository root with Python 3, without -O."""
from collections import deque
from itertools import combinations, product
from pathlib import Path
import runpy

lib = runpy.run_path(str(Path(__file__).with_name("check-shortest-cuts.py")))
cuts, shortest, rank = (lib[k] for k in ("cuts", "shortest", "rank"))

def distances(n, fs):
    back = {p: [] for p in combinations(range(n), 2)}
    d = {}
    for p in back:
        for f in fs:
            a, b = sorted(map(f.__getitem__, p))
            if a == b:
                d[p] = 1
            else:
                back[a,b].append(p)
    queue = deque(d)
    while queue:
        p = queue.popleft()
        for q in back[p]:
            if q not in d:
                d[q] = d[p]+1
                queue.append(q)
    assert len(d) == len(back)
    return d

def test(n, fs, w, d):
    L = len(w)
    P,T = cuts(n,fs,w)
    edges = []
    rows = []
    prev = L
    for i in range(L):
        S = sorted(set(P[i]))
        h = max(d[p] for p in combinations(S,2))
        slack = L-i-h
        assert 0 <= slack <= prev
        prev = slack
        if i == 0 or slack:
            continue
        x,y = next(p for p in combinations(S,2) if d[p] == h)
        B = {q for q in range(n) if T[i][q] == T[i][x]}
        assert y in B and all(not (a in B and b in B) for a,b,_ in edges)
        edges.append((x,y,B))
        rows.append([(int(a==x)-int(a==y))*(int(b in B)-int(n-1 in B))
                     for a in range(n-1) for b in range(n-1)])
    assert prev == 0
    m = len(edges)
    # Remove a whole star if its only possible local relation fails.
    # Otherwise remove just the entries forced to vanish.
    active = set(range(m))
    while True:
        remove = set()
        for x in range(n):
            star = [i for i in sorted(active) if x in edges[i][:2]]
            if not star:
                continue
            sums = [0]*n
            for i in star:
                a,b,B = edges[i]
                c = 1-sums[a+b-x]
                if c == 0:
                    remove.add(i)
                for z in B:
                    sums[z] += c
            if sums != [1]*n:
                remove.update(star)
        if not remove:
            break
        active -= remove
    r = rank(rows)
    # Full rank modulo a prime implies full rank over the rationals.
    # A failed draw here would require separate rational analysis.
    assert r == m, (n,fs,w,edges,r)
    return m,len(active)

if __name__ == "__main__":
    for n in range(2,5):
        count = tail = left = 0
        for fs in combinations(product(range(n),repeat=n),2):
            d = None
            for w in shortest(n,fs):
                if d is None:
                    d = distances(n,fs)
                m,u = test(n,fs,w,d)
                count += 1
                tail += m
                left += u
        print(n,count,"words",tail,"tight internal cuts",left,"unpruned")
    for n in range(3,16):
        fs = (tuple((i+1)%n for i in range(n)),tuple(range(n-1))+(0,))
        w = (1,)+((0,)*(n-1)+(1,))*(n-2)
        print("classical",n,test(n,fs,w,distances(n,fs)))
    import random
    from itertools import islice
    rng = random.Random(732)
    for n in range(6,11):
        count = tail = left = large = 0
        for fs in lib["samples"](n,rng):
            d = None
            for w in islice(shortest(n,fs),2):
                if d is None:
                    d = distances(n,fs)
                m,u = test(n,fs,w,d)
                count += 1
                tail += m
                left += u
                large += int(m>=9)
        print(n,count,"sample words",tail,"tight cuts",left,"unpruned",large,"tails >=9")
