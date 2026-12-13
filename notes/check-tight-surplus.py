"""Finite checks for tight-surplus.md, Python 3.10+, assertions enabled."""
from itertools import combinations
from pathlib import Path
import runpy

here = Path(__file__).parent
lib = runpy.run_path(str(here/"check-triangular-reserve.py"))
rank = lib["rank"]


def graph_check():
    # After deleting the high matching and at most one low edge the
    # remaining graph is bipartite. Fix a canonical labelled matching.
    count = 0
    for v in range(5,9):
        edges = list(combinations(range(v),2))
        for m in range(v//2+1):
            H = {(2*i,2*i+1) for i in range(m)}
            for extra in [None]+[e for e in edges if e not in H]:
                for A in range(1<<(v-1)):
                    # Include every possible crossing edge. This preserves
                    # universality, the lower edge bound and alpha <= 2.
                    E = H | {e for e in edges if e==extra or
                             ((A>>e[0])^(A>>e[1]))&1}
                    count += 1
                    if len(E)<9 or any(e not in E for e in edges if e[0]<2*m):
                        continue
                    assert any(all(e not in E for e in combinations(Y,2))
                               for Y in combinations(range(v),3))
    print("bipartite completions",count)


def check(n,F,w):
    T,H,_ = lib["data"](n,F,w,lib["distances"](n,F))
    weights = {}
    groups = {}
    for i,(x,y) in H:
        masks = [sum(1<<j for j in range(n) if t[j]==a)
                 for t in (T[i],T[i+1]) for a in set(t)-{t[0]}]
        weights[x,y] = rank(masks)
        assert weights[x,y]>=max(2,len(set(T[i])))
        groups[x,y] = [(f<<(n*x)) ^ (f<<(n*y)) for f in masks]

    def verify(E):
        stars = [[] for _ in range(n)]
        for x,y in E:
            stars[x].append((y,weights[x,y]))
            stars[y].append((x,weights[x,y]))
        V = sum(1<<x for x in range(n) if stars[x])
        dp = {0:0}
        sub = 0
        while sub!=V:
            sub = (sub-V)&V
            best = 0
            for x in range(n):
                if not (sub>>x)&1:
                    continue
                prior = sub^(1<<x)
                r = [d for y,d in stars[x] if (prior>>y)&1]
                best = max(best,dp[prior]+max([len(r)]+r))
            dp[sub] = best
        actual = rank(f for e in E for f in groups[e])
        assert actual>=dp[V]>=len(E)+(3 if len(E)>=9 else int(bool(E)))
        return dp[V],actual

    E = list(groups)
    print(n,len(E),*verify(E),flush=True)
    if len(E)<=12:
        for k in range(len(E)):
            for part in combinations(E,k):
                verify(part)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    graph_check()
    for n in (4,5,8,13):
        check(n,(tuple(range(1,n))+(0,),tuple(range(n-1))+(0,)),
              (1,)+((0,)*(n-1)+(1,))*(n-2))
    delay = runpy.run_path(str(here/"check-delay-obstruction.py"))
    F,chunks = delay["timer"]()
    check(20,tuple(F.values()),tuple(list(F).index(c) for c in "".join(chunks)))
