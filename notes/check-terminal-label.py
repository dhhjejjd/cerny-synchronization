"""Checks for terminal-label.md. Python 3.10+, assertions enabled."""
from itertools import combinations,product,islice
from pathlib import Path
import random,runpy

old = runpy.run_path(str(Path(__file__).with_name("check-double-links.py")))
lib,r = old["lib"],old["r"]


def canonical(t):
    labels = {}
    return tuple(labels.setdefault(x,len(labels)) for x in t)


def local():
    # Every proper projected image has size two or three.
    Q = range(4)
    images = [s for k in (2,3) for s in combinations(Q,k)]
    assert len(images)==10
    choices = {canonical(t) for t in product(Q,repeat=4)}
    good = [t for t in choices if all(len({t[x] for x in s})>1 for s in images)]
    assert good==[tuple(Q)]
    # The exceptional last transition has height three with three or
    # fewer blocks immediately before it.
    for j in range(1,51):
        for b in (0,1):
            for special in (0,1):
                # At most one cycle per component, at most j-1 doubles.
                for links in range(j+1):
                    for doubles in range(min(j-1,links)+1):
                        for omitted in (0,1):
                            excess = links+doubles+omitted+special-2*j
                            if excess>0:
                                assert (special,omitted,links,doubles)==(1,1,j,j-1)
                                assert excess==1


def check(n,F,w):
    P,T = lib["cuts"](n,F,w)
    B = [tuple(sum(1<<x for x in range(n) if t[x]==a)
               for a in set(t)-{t[0]}) for t in T]
    k = max((i for i in range(1,len(w)) if len(B[i])==1),default=-1)
    W = {i:B[i]+B[i+1] for i in range(1,len(w))
         if len(B[i])<=2 and len(B[i+1])<=3}
    W = {i:A for i,A in W.items() if r(A)<=3}
    labels = []
    ten = []
    for i,A in W.items():
        if r(A)!=3 or any(r(A+V)==3 for V in labels):
            continue
        labels.append(A)
        J = [j for j,V in W.items() if r(A+V)==3]
        atoms = canonical(zip(T[i],T[i+1]))
        if len(set(atoms))==4:
            sets = [frozenset(atoms[x] for x in P[j]) for j in J]
            assert all(2<=len(s)<=3 for s in sets) and len(set(sets))==len(J)
        else:
            assert len(J)<=7
        if len(J)==10:
            last = max(J)
            assert len(B[last+1])==3 and len(B[last])<=2
            assert canonical(T[last+1])==atoms
            ten.append(last)
    assert len(ten)<=1
    edges = []
    shared = set()
    for i,j in combinations(range(len(labels)),2):
        witnesses = [s for s,V in W.items() if s!=k and len(B[s])==1
                     and r(labels[i]+V)==r(labels[j]+V)==3]
        if witnesses:
            edges.append((i,j))
            shared.add(min(s for s,V in W.items() if len(B[s])==1
                           and r(V+W[witnesses[0]])==2))
    parent = list(range(len(labels)))
    def root(x):
        while x!=parent[x]:
            x = parent[x]
        return x
    cycle = False
    for i,j in edges:
        x,y = root(i),root(j)
        if x==y:
            cycle = True
        parent[x] = y
    if cycle:
        print("cycle: vertices, edges, distinct planes",len(labels),len(edges),len(shared))
    return int(bool(edges)),int(cycle),int(bool(ten))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    local()
    rng = random.Random(732)
    for n in range(6,11):
        counts = [0,0,0]
        words = 0
        for F in lib["samples"](n,rng):
            for w in islice(lib["shortest"](n,F),2):
                words += 1
                for j,x in enumerate(check(n,F,w)):
                    counts[j] += x
        print(n,words,counts,flush=True)
    for n in range(3,15):
        F = (tuple(range(1,n))+(0,),tuple(range(n-1))+(0,))
        w = (1,)+((0,)*(n-1)+(1,))*(n-2)
        check(n,F,w)
