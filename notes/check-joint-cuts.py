"""Check joint-cuts.md. Python 3.10+, assertions enabled."""
from functools import cache
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import runpy

old = runpy.run_path(str(Path(__file__).with_name("check-split-rank.py")))
prior = old["prior"]
lib = old["lib"]
rank = lib["rank"]


def partitions(mask):
    # Each block is a bit set. Canonical order by least member.
    if not mask:
        yield ()
        return
    first = mask & -mask
    for P in partitions(mask^first):
        yield (first,)+P
        for j,b in enumerate(P):
            yield (first|b,)+P[:j]+P[j+1:]


def analyse(data,n,rational=False):
    def vectors(P):
        for s,W in data:
            hits = [i for i,b in enumerate(P) if s&b]
            for y in hits[1:]:
                x = hits[0]
                for f in W:
                    if rational:
                        yield {(i,j):Fraction(a) for i,a in [(x,1),(y,-1)]
                               for j in range(n) if f>>j&1}
                    else:
                        yield (f<<(n*x))^(f<<(n*y))

    @cache
    def projection(P):
        return (prior["delay"]["rank"] if rational else rank)(vectors(P))

    @cache
    def score(A,arity):
        return max((projection(P)+sum(score(b,arity) for b in P)
                    for P in partitions(A) if 2<=len(P)<=arity),default=0)

    H2,H3 = score(15,2),score(15,3)
    R = projection((1,2,4,8))
    if rational:
        witness = next(P for P in partitions(15) if len(P)==3 and
                       projection(P)+sum(score(b,3) for b in P)==H3)
        print("rational",H2,H3,R,"blocks",witness,"root",projection(witness))
        return H2,H3,R
    cuts = list(old["tree_cuts"](data))
    F = sum(r for a,b,r in cuts)
    def gain(J):
        parts = sorted(components)
        for i in J:
            A,B,_ = cuts[i]
            parts = [z for p in parts for z in (p&A,p&~A) if z]
        return projection(tuple(parts))-sum(cuts[i][2] for i in J)

    # Distinct original components must be separated at the outset.
    components = set(a|b for a,b,r in cuts)
    assert gain([])==0
    selected = []
    value = 0
    while value<R-F:
        candidates = [(gain(selected+[i]),i) for i in range(len(cuts)) if i not in selected]
        new,i = max(candidates)
        assert new>value
        selected.append(i)
        value = new
        assert value>=len(selected)
    assert F<=H2<=H3<=R and H3>=min(R,F+2) and H2>=min(R,F+1)
    return H2,H3,R


def check(F,chunks):
    n = len(next(iter(F.values())))
    w = "".join(chunks)
    P,T = lib["cuts"](n,F,w)
    I = [len("".join(chunks[:j])) for j in range(1,10)]
    base = [(sum(1<<x for x in set(P[i])),
             [sum(1<<j for j in range(n) if t[j]==a)
              for t in (T[i],T[i+1]) for a in set(t)-{t[0]}]) for i in I]
    if n==264:
        assert analyse([base[j-1] for j in (1,4,5,8,9)],n,True)==(13,14,14)
    count = [0,0]
    for k in range(1,10):
        for data in combinations(base,k):
            H2,H3,R = analyse(data,n)
            count[0] += H2==R
            count[1] += H3==R
    print(n,count)
    assert count[1]==511


def packing():
    P,_ = lib["cuts"](4,prior["BASE"],prior["WORD"])
    pairs = "01 02 03 01 02 03 01 23 13 12".split()
    levels = [2,2,2,1,1,1,3,3,3,4]
    rows = []
    for i,(pair,j) in enumerate(zip(pairs,levels)):
        a,b = map(int,pair)
        assert {a,b}<=set(P[i])
        rows.append(((1<<a)^(1<<b))<<(4*j))
    assert rank(rows)==10
    boundary = [(sorted(set(P[i])),2 if i<=6 else 3) for i in range(1,10)]
    assert prior["layers"]["score"](4,boundary)==8
    for j in range(9):
        assert not prior["layers"]["match"](4,boundary[:j]+boundary[j+1:])
    for k in (6,7):
        F,c = prior["binary"](k)
        R = prior["layers"]["records"](len(F["0"]),F,"".join(c))
        for i,part in enumerate(c):
            offset = len("".join(c[:i]))
            assert all(R[offset+j][1]>=levels[i] for j in range(1,len(part)))
        assert not prior["layers"]["match"](len(F["0"]),R[:k]+R[k+1:])


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    packing()
    check(*prior["timer"]())
    for k in (6,7):
        check(*prior["binary"](k))
