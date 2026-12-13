"""Binary checks for split-rank.md. Python 3.10+, assertions enabled."""
from functools import cache
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import runpy

prior = runpy.run_path(str(Path(__file__).with_name("check-layer-obstruction.py")))
lib = prior["lib"]
rank = lib["rank"]


def template():
    prior["templates"]()
    order = "0132"
    rows = [[] for _ in order]
    for pair,m in zip("01 02 01 01 02 03 01 23 13 12".split(),
                      [32,66,132,168,106,198,28,172,106,32]):
        rows[max(order.index(x) for x in pair)].append(m)
    assert sum(map(rank,rows))==10


def rational(data,n):
    # Exact ranks for the one five-position example in the note.
    def vector(f,x=0):
        return {n*x+j:Fraction(1) for j in range(n) if (f>>j)&1}

    def full(f,x,y):
        return vector(f,x) | {j:-z for j,z in vector(f,y).items()}

    r = prior["delay"]["rank"]
    @cache
    def best(A):
        value = 0
        X = (A-1)&A
        while X:
            Y = A^X
            if X<Y:
                gain = r(vector(f) for s,W in data if s&X and s&Y for f in W)
                value = max(value,best(X)+best(Y)+gain)
            X = (X-1)&A
        return value
    R = r(full(f,x,y) for s,W in data for x,y in combinations(range(4),2)
          if s>>x&1 and s>>y&1 for f in W)
    print("rational example",best(15),R)
    return best(15),R


def tree_cuts(data):
    # Kruskal on the four output states.
    components = [1<<x for x in range(4)]
    tree = []
    for s,W in sorted(data,key=lambda z:-rank(z[1])):
        a = (s&-s).bit_length()-1
        for b in range(4):
            if not (s>>b)&1 or components[a]==components[b]:
                continue
            tree.append((a,b,W))
            merged = components[a]|components[b]
            components = [c if not c&merged else merged for c in components]
    for e,(a,b,W) in enumerate(tree):
        side = 1<<a
        for _ in tree:
            for j,(x,y,_) in enumerate(tree):
                if j!=e and (side>>x&1 or side>>y&1):
                    side |= (1<<x)|(1<<y)
        yield side,components[a]^side,rank(W)


def check(F,chunks):
    n = len(next(iter(F.values())))
    w = "".join(chunks)
    P,T = lib["cuts"](n,F,w)
    masks = [[sum(1<<j for j in range(n) if t[j]==a)
              for t in (T[i],T[i+1]) for a in set(t)-{t[0]}]
             for i in range(len(w))]
    groups = []
    for i,W in enumerate(masks):
        S = sorted(set(P[i]),key=lambda x:(x//4,"0132".index(str(x%4))))
        groups.append([f<<(n*x) for x in S[1:] for f in W])
    lib["old"]["lib"]["representatives"](groups)

    I = [len("".join(chunks[:i])) for i in range(1,10)]
    base = [(sum(1<<x for x in set(P[i])),masks[i]) for i in I]
    if n==264:
        assert rational([base[j-1] for j in (1,4,5,8,9)],n)==(13,14)
    exact = gains = 0
    for k in range(1,10):
        for data in combinations(base,k):
            def crossing(A,B):
                return rank(f for s,W in data if s&A and s&B for f in W)

            @cache
            def best(A):
                value = 0
                X = (A-1)&A
                while X:
                    Y = A^X
                    if X<Y:
                        value = max(value,best(X)+best(Y)+crossing(X,Y))
                    X = (X-1)&A
                return value

            R = rank((f<<(n*x))^(f<<(n*y)) for s,W in data
                     for x,y in combinations(range(4),2) if s>>x&1 and s>>y&1
                     for f in W)
            cuts = list(tree_cuts(data))
            F0 = sum(r for A,B,r in cuts)
            H = best(15)
            extra = [crossing(A,B)-r for A,B,r in cuts]
            assert min(extra)>=0 and F0+max(extra)<=H<=R<=F0+sum(extra)
            assert (R==F0)==(H==F0) and 3*(H-F0)>=R-F0
            assert H>=k
            exact += H==R
            gains += H>F0
    print(n,"states, nine cuts",F0,H,R,"exact",exact,"strict gains",gains)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    template()
    check(*prior["timer"]())
    for k in (6,7):
        check(*prior["binary"](k))

