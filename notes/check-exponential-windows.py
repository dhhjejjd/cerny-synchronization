"""Python 3.10+, assertions enabled. Checks for exponential-windows.md."""
from pathlib import Path
from itertools import combinations,product
from math import comb
import runpy

here = Path(__file__).parent
delay = runpy.run_path(str(here/"check-delay-obstruction.py"))
cuts = runpy.run_path(str(here/"check-shortest-cuts.py"))["cuts"]


def family(k):
    Q = frozenset(range(6*k))
    A = []
    for X in combinations(range(3*k),2*k):
        A.extend((frozenset(X),frozenset(x+3*k for x in X)))
    S = []
    for i,a in enumerate(A):
        if i:
            S.append(a|A[i-1])
        S.append(Q-a)
    return Q,S


def check_data(k):
    Q,S = family(k)
    m = len(S)
    assert len(set(S))==m==4*comb(3*k,k)-1
    assert S[0]|S[2]==Q and all(len(s)==4*k for s in S)
    rows = []
    for i,s in enumerate(S):
        rows.append({x:int(x in s)-int(0 in s) for x in Q if (x in s)!=(0 in s)})
        if i>=2 and i%2==0:
            assert all(sum(x not in t for t in S[i-2:i+1])==1 for x in Q)
    from fractions import Fraction
    r = delay["rank"]([{x:Fraction(v) for x,v in row.items()} for row in rows])
    assert r==6*k-1
    print(k,(m-1)//2,r)
    if k<=2:
        # Full-fibre transition on supports. Test every noninitial command.
        for j in range(1,m):
            for s in [Q]+S:
                out = set()
                for x in s:
                    out.update(S[j] if x in S[j-1] else Q-S[j])
                assert out==(S[j] if s==S[j-1] else Q)


def small():
    # One three-block window, using the same realization with singleton blocks.
    n,m,D = 3,3,2
    H = m+1
    Q = set(range(n))
    S = [Q-{j} for j in range(m)]
    states = list(product(range(n),range(2),range(D**m),range(H)))
    index = {s:i for i,s in enumerate(states)}
    def step(s,a):
        x,b,u,t = s
        if a=="z":
            return x,b,(u+1)%D**m,0
        if a=="c":
            if t<H-1:
                return x,b,u,t+1
            v = int(x not in S[-1])
            return (2 if v else 0),v,0,H-1
        target = sorted(S[a] if a==0 or x in S[a-1] else Q-S[a])
        return target[(u%D)%len(target)],b,u//D,0
    F = {a:tuple(index[step(s,a)] for s in states) for a in [0,1,2,"z","c"]}
    w = [0,1,2]+["c"]*H
    P,T = cuts(len(states),F,w)
    used = set()
    for i in range(len(w)):
        x = 0 if i==0 else min(S[min(i,m)-1])
        u = D**(m-i)-1 if i<=m else 0
        pair = {index[x,b,u,max(0,i-m)] for b in range(2)}
        assert pair<=set(P[i]) and pair.isdisjoint(used)
        assert len(set(T[max(i,1)]))>1
        used.update(pair)
    for i in range(m):
        assert len(set(T[i+1]))==2
        assert all(states[y][1]==int(s[0] not in S[i]) for s,y in zip(states,T[i+1]))
    named = {str(a):row for a,row in F.items()}
    delay["check_paths"](named,frozenset(index.values()),"012cccc")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    small()
    for k in range(1,6):
        check_data(k)
