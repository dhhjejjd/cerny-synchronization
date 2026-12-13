"""Checks for mixed-labels.md, Python 3.10+, assertions enabled."""
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from pathlib import Path
import runpy

prior = runpy.run_path(str(Path(__file__).with_name("check-layer-obstruction.py")))
lib = prior["lib"]


def arithmetic():
    # H counts t=3, L counts t=2 other than k, U counts unshared lows.
    for kind,Lmax,Hmax in [("two",2,0),("other",4,2),("four",6,6)]:
        for e in range(1,9):
            for H,L,U in product(range(Hmax+1),range(Lmax+1),range(Lmax+1)):
                if U>L or H+U>2**(e+1)-e-2 or H>e*(e+1)//2:
                    continue
                if kind=="four" and (H+L>10 or (e<=3 and L>3)):
                    continue
                doubled = 2*H+L+U
                capacity = (2 if kind=="two" else 3)*e
                assert doubled<=2*capacity
                if doubled==2*capacity:
                    assert (kind,e,H,L,U) in {("four",3,6,3,3),("other",1,1,4,0)}
    # Illustrative barycentric coefficients. The paper proof is unrestricted.
    for a,b,c in product(range(-4,6),repeat=3):
        row = (a,b,c,1-a-b-c)
        if row.count(0)==3:
            continue
        assert sum(sum(x*y for x,y in zip(row,bits)) in (0,1)
                   for bits in product((0,1),repeat=4))<=12
        assert sum(sorted([row[i]+row[j]]+[row[t] for t in range(4)
                   if t not in (i,j)])==[0,0,1] for i,j in combinations(range(4),2))<=2


@cache
def rank(masks):
    return prior["delay"]["rank"](
        {j:Fraction(1) for j in range(m.bit_length()) if m>>j&1} for m in masks)


def r(W):
    return rank(tuple(sorted(set(W))))


def check(n,F,w):
    P,T = lib["cuts"](n,F,w)
    B = [tuple(sum(1<<x for x in range(n) if t[x]==a)
               for a in set(t)-{t[0]}) for t in T]
    W = {i:B[i]+B[i+1] for i in range(1,len(w))}
    t = [len(b)+1 for b in B]
    k = max((i for i in W if t[i]==2),default=-1)
    four = other = 0
    W = {j:A for j,A in W.items() if max(t[j],t[j+1]-1)<=3}
    for i,A in W.items():
        h = r(A)
        if h not in (2,3):
            continue
        atoms = len(set(zip(T[i],T[i+1])))
        included = [j for j,V in W.items() if r(A+V)==h]
        L = [j for j in included if t[j]==2 and j!=k]
        H = [j for j in included if t[j]==3]
        assert all(not set(P[j])<=set(P[u]) for j,u in combinations(included,2))
        if h==2:
            assert len(L)<=2 and not H
        elif atoms==4:
            four += 1
            assert len(H)<=6 and len(L)<=6 and len(included)<=10
        else:
            other += 1
            assert atoms>4 and len(H)<=2 and len(L)<=4
            if len(L)==4:
                assert L==list(range(L[0],L[0]+4))
                assert r(tuple(f for j in L for f in B[j]))==3
    return four,other


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    arithmetic()
    for n in (2,3,4):
        a=b=words=0
        for F in combinations(product(range(n),repeat=n),2):
            for w in lib["shortest"](n,F):
                u,v = check(n,F,w)
                a += u
                b += v
                words += 1
        print(n,words,a,b)
    for F,c in (prior["timer"](),prior["binary"](6),prior["binary"](7)):
        n = len(next(iter(F.values())))
        print(n,check(n,F,"".join(c)))
