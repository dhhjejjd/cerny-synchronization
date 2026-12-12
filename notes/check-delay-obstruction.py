"""Exact checks for delay-obstruction.md. Run with Python 3.10+."""
from collections import deque
from fractions import Fraction
from itertools import combinations

BASE = dict(a=(0,2,3,1), b=(0,1,3,2), c=(0,2,2,3), d=(2,3,0,0))
WORD = "cabcbadabc"
COST = dict(a=2,b=1,c=1,d=5)
CODE = dict(a="0011011", b="00101", c="00111", d="0011010"+"1"*11)
SIGNATURE = [
    ("023", ["1"]), ("013", ["2"]), ("012", ["3"]),
    ("02", ["13"]), ("03", ["12"]), ("01", ["23"]),
    ("23", ["0","1"]), ("13", ["0","2"]), ("12", ["0","3"])
]


def weighted(cost, total):
    def step(s, z):
        return frozenset(BASE[z][x] for x in s)

    sets = [frozenset(s) for r in range(1,5) for s in combinations(range(4),r)]
    dist = {s: 0 if len(s)==1 else float("inf") for s in sets}
    for _ in sets:
        for s in sets:
            dist[s] = min(dist[s], min(cost[z]+dist[step(s,z)] for z in BASE))
    for s in sets[4:]:
        assert dist[s] == min(cost[z]+dist[step(s,z)] for z in BASE) < float("inf")
    s = sets[-1]
    assert dist[s] == total
    for a in WORD:
        assert [z for z in BASE if cost[z]+dist[step(s,z)] == dist[s]] == [a]
        s = step(s,a)
    assert len(s)==1
    expected = {17:[9,12,11,1,2,4,13,14,16,5,17], 69:[35,47,42,5,10,17,52,57,64,22,69]}
    assert [dist[s] for s in sets[4:]] == expected[total]


def timer():
    F = {z: tuple(row[x] if t+1>=COST[z] else x for t in range(5)
                  for x in range(4)) for z,row in BASE.items()}
    F["t"] = tuple(4*min(4,t+1)+x for t in range(5) for x in range(4))
    return F, ["t"*(COST[z]-1)+z for z in WORD]


def binary(k):
    codes = {z:"".join(b*k for b in w) for z,w in CODE.items()}
    P = sorted({v[:i] for v in codes.values() for i in range(len(v))})
    assert len(P)==22*k-3
    F = {}
    for c in "01":
        row = []
        for p in P:
            t = p+c
            z = next((a for a in codes if codes[a]==t),None)
            q = max((s for s in P if t.endswith(s)),key=len)
            row.extend(4*P.index(q)+(x if z is None else BASE[z][x]) for x in range(4))
        F[c] = tuple(row)
    return F, [codes[x] for x in WORD]


def check_paths(F, Q, word):
    for x in Q:
        seen = {x}
        todo = [x]
        while todo:
            v = todo.pop()
            for row in F.values():
                if row[v] not in seen:
                    seen.add(row[v])
                    todo.append(row[v])
        assert seen==Q

    D = {Q:(0,1,"")}
    q = deque([Q])
    while q:
        S = q.popleft()
        d,count,w = D[S]
        for z,row in F.items():
            B = frozenset(row[x] for x in S)
            if B not in D:
                D[B] = d+1,count,w+z
                q.append(B)
            elif D[B][0]==d+1:
                D[B] = d+1,count+D[B][1],D[B][2]
    winners = [v for s,v in D.items() if len(s)==1 and v[0]<=len(word)]
    assert winners==[(len(word),1,word)]
    print(len(Q), "states,", len(D), "reachable subsets, unique minimum", len(word))


def spaces(F, Q, chunks):
    w = "".join(chunks)
    S = Q
    i = 0
    for part,(data,ext) in zip(chunks[:-1],SIGNATURE,strict=True):
        for z in part:
            S = {F[z][x] for x in S}
        i += len(part)
        T = list(range(len(Q)))
        for z in w[i:]:
            T = [F[z][x] for x in T]
        assert S==set(map(int,data)) and len({T[x] for x in S})==1
        blocks = {frozenset(x for x in Q if T[x]==v)
                  for v in set(T)-{T[min(S)]}}
        assert blocks=={frozenset(x for x in Q if str(x%4) in e) for e in ext}
        yield [{(r,x):Fraction(sign) for x in b for r,sign in [(min(S),1),(y,-1)]}
               for b in blocks for y in S-{min(S)}]


def rank(A):
    basis={}
    for a in A:
        v=dict(a)
        while v:
            k=min(v)
            b=v[k]
            if k not in basis:
                basis[k]={i:x/b for i,x in v.items()}
                break
            for i,x in basis[k].items():
                v[i]=v.get(i,0)-b*x
                if not v[i]:
                    del v[i]
    return len(basis)


def check(pair,n,length):
    F,chunks = pair
    Q = frozenset(range(n))
    assert all(len(row)==n and set(row)<=Q for row in F.values())
    assert len("".join(chunks))==length
    check_paths(F,Q,"".join(chunks))
    A = list(spaces(F,Q,chunks))
    for r in range(1,10):
        for sub in combinations(A,r):
            d = rank(v for space in sub for v in space)
            assert d>=r if r<9 else d==8
    print("only deficiency among 511 selections: nine cuts, rank eight")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    weighted(COST,17)
    weighted({z:len(w) for z,w in CODE.items()},69)
    check(timer(),20,17)
    for k in (1,2):
        check(binary(k),88*k-12,69*k)
