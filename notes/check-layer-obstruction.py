"""Checks for layer-obstruction.md. Python 3.10+, assertions enabled."""
from pathlib import Path
from itertools import combinations
import runpy

here = Path(__file__).parent
delay = runpy.run_path(str(here/"check-delay-obstruction.py"))
layers = runpy.run_path(str(here/"check-forest-layers.py"))
lib = layers["lib"]
BASE, WORD = delay["BASE"], delay["WORD"]


def timer():
    cost = dict(a=2,b=1,c=2,d=6)
    def action(z,t,x):
        if t+1>=cost[z]:
            return BASE[z][x]
        if z=="d" and t==4:
            return BASE["c"][x]
        return x
    F = {z:tuple(action(z,t,x) for t in range(6) for x in range(4)) for z in BASE}
    F["t"] = tuple(4*min(5,t+1)+x for t in range(6) for x in range(4))
    return F,["t"*(cost[z]-1)+z for z in WORD]


def binary(k):
    tags = dict(a="11011",b="101",c="111",d="110101")
    codes = {z:("000"+s).ljust(k*delay["COST"][z],"1") for z,s in tags.items()}
    actions = {v:z for z,v in codes.items()}
    actions.update({v[1:]:("c" if z=="d" else None) for z,v in codes.items()})
    phases = sorted({v[:i] for v in actions for i in range(len(v))})
    assert len(phases)==18*k-42
    F = {}
    for bit in "01":
        row = []
        for s in phases:
            t = s+bit
            z = actions.get(t)
            j = phases.index(max((p for p in phases if t.endswith(p)),key=len))
            row.extend(4*j+(x if z is None else BASE[z][x]) for x in range(4))
        F[bit] = tuple(row)
    return F,[codes[z] for z in WORD]


def templates():
    P,T = lib["cuts"](4,BASE,WORD)
    pairs = "01 02 01 01 02 03 01 23 13 12".split()
    masks = [32,66,132,168,106,198,28,172,106,32]
    for fallback in (False,True):
        rows = []
        for i,(pair,m) in enumerate(zip(pairs,masks)):
            x,y = map(int,pair)
            assert {x,y}<=set(P[i])
            tail = T[i+1]
            if fallback and WORD[i]=="d":
                tail = tuple(tail[z] for z in BASE["c"])
            f = T[i]+tail
            assert m in {sum(1<<j for j in range(8) if f[j]==a) for a in set(f)}
            assert m&1==0
            rows.append((m<<(8*x))^(m<<(8*y)))
        assert lib["rank"](rows)==10


def check(F,chunks,length):
    n = len(next(iter(F.values())))
    w = "".join(chunks)
    assert len(w)==length
    delay["check_paths"](F,frozenset(range(n)),w)
    I = [len("".join(chunks[:j])) for j in range(1,10)]
    R = layers["records"](n,F,w)
    selected = [R[i] for i in I]
    assert [s for s,r in selected]==[list(map(int,s)) for s,_ in delay["SIGNATURE"]]
    assert [r for s,r in selected]==[2]*6+[3]*3
    assert layers["score"](n,selected)==8 and layers["match"](n,R)
    for j in range(1,9):
        assert all(layers["score"](n,H)>=j for H in combinations(selected,j))
    P,T = lib["cuts"](n,F,w)
    lists = []
    for i,(S,r) in enumerate(R):
        masks = [sum(1<<j for j in range(n) if t[j]==a)
                 for t in (T[i],T[i+1]) for a in set(t)-{t[0]}]
        lists.append([(m<<(n*S[0]))^(m<<(n*y)) for y in S[1:] for m in masks])
    lib["old"]["lib"]["representatives"](lists)
    print("nine-cut binary rank",lib["rank"]([v for i in I for v in lists[i]]),
          "all positions independent")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    delay["weighted"](delay["COST"],17)
    templates()
    check(*timer(),21)
    for k in (6,7):
        check(*binary(k),17*k)
