"""Checks for double-links.md. Python 3.10+, assertions enabled."""
from itertools import combinations, product, islice
from pathlib import Path
import random, runpy

old = runpy.run_path(str(Path(__file__).with_name("check-mixed-labels.py")))
lib,r = old["lib"],old["r"]


def group_check(B,labels):
    # B contains the normalized two-block indicators in chronological order.
    assert len(set(B))==len(B)
    planes = {}
    for i in range(len(B)-1):
        pair = B[i:i+2]
        key = next((A for A in planes if r(A+pair)==2),pair)
        planes.setdefault(key,[]).append(i)
    double = {}
    for A,indices in planes.items():
        assert len(indices)<=2
        if len(indices)==2:
            i,j = indices
            assert j==i+1
            double[A] = i
    for W in labels:
        starts = sorted(i for A,i in double.items() if r(W+A)==3)
        assert len(starts)<=2
        if len(starts)==2:
            assert starts[1]==starts[0]+2
    return len(double)


def word(n,F,w):
    P,T = lib["cuts"](n,F,w)
    B = [tuple(sum(1<<x for x in range(n) if t[x]==a)
               for a in set(t)-{t[0]}) for t in T]
    binary = tuple(row[0] for row in B if len(row)==1)
    labels = []
    for i in range(1,len(w)):
        W = B[i]+B[i+1]
        if len(B[i])>2 or len(B[i+1])>3 or r(W)!=3:
            continue
        if not any(r(V+W)==3 for V in labels):
            labels.append(W)
        if len(set(zip(T[i],T[i+1])))==4:
            continue
        assert sum(r(W+B[j]+B[j+1])==3 for j in range(1,len(w))
                   if len(B[j])<=2 and len(B[j+1])<=3)<=7
    d = group_check(binary,labels)
    links = 0
    for U,V in combinations(labels,2):
        uses = [j for j in range(len(binary)-1)
                if r(U+binary[j:j+2])==r(V+binary[j:j+2])==3]
        assert len(uses)<=2
        if len(uses)==2:
            assert uses[1]==uses[0]+1
        links += bool(uses)
    return bool(d),bool(links)


def partition_test():
    # All ordered pairs of three-block partitions on six labelled points.
    spaces = set()
    for v in product(range(3),repeat=5):
        a = (0,)+v
        if 1 not in a or 2 not in a:
            continue
        x,y = sorted(sum(1<<j for j,z in enumerate(a) if z==k) for k in (1,2))
        spaces.add((x,y,x|y))
    count = 0
    for A in spaces:
        for B in spaces:
            if A!=B and r(A+B)==3:
                assert len(set(A)&set(B))==1
                count += 1
    print("three-block spaces and ordered overlaps",len(spaces),count)
    # Abstract time lists, without asserting word realizability.
    for length in range(2,10):
        n = length+2
        full = (1<<n)-1
        seq = [full^1]
        for j in range(1,length+1):
            seq.extend((1<<j,full^((1<<(j+1))-1)))
        labels = [tuple(seq[j:j+5]) for j in range(0,len(seq)-4,2)]
        assert all(r(W)==3 for W in labels)
        assert group_check(tuple(seq),labels)==length


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    partition_test()
    rng = random.Random(732)
    for n in range(6,11):
        size = doubles = links = 0
        for F in lib["samples"](n,rng):
            for w in islice(lib["shortest"](n,F),2):
                a,b = word(n,F,w)
                size += 1
                doubles += a
                links += b
        print(n,size,doubles,links,flush=True)
