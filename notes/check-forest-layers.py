"""Python 3.10+, assertions on. Forest layers and explicit failure witnesses."""
from pathlib import Path
from itertools import islice, combinations, product
import random, runpy

here = Path(__file__).parent
lib = runpy.run_path(str(here/"check-triangular-reserve.py"))


def height(A,B):
    # One connected component per class of the join of the partitions.
    parts = []
    for a,b in zip(A,B):
        block = {(0,a),(1,b)}
        keep = []
        for other in parts:
            if block & other:
                block |= other
            else:
                keep.append(other)
        parts = keep+[block]
    r = len(set(A))+len(set(B))-len(parts)-1
    assert r == lib["rank"](sum(1<<j for j,z in enumerate(t) if z==a)
                            for t in (A,B) for a in set(t)-{t[0]})
    assert r>=len(set(A))
    return r


def records(n,F,w):
    P,T = lib["cuts"](n,F,w)
    return [(sorted(set(P[i])),height(T[i],T[i+1])) for i in range(len(w))]


def score(n,R):
    # Descending Kruskal on one star per clique.
    parent = list(range(n))
    def root(x):
        while x!=parent[x]:
            x = parent[x]
        return x
    total = 0
    for S,r in sorted(R,key=lambda q:-q[1]):
        for y in S[1:]:
            x,z = root(S[0]),root(y)
            if x!=z:
                parent[z] = x
                total += r
    return total


def match(n,R):
    # Binary incidence vectors in disjoint copies of the state set.
    sol = []
    basis = lib["old"]["lib"]["basis"]
    reduce_by = lib["old"]["lib"]["reduce_by"]
    for start in range(len(R)):
        piv = basis(sol)
        todo = [start]
        parent = {start:None}
        def find():
            for i in todo:
                S,r = R[i]
                for j in range(r-1,-1,-1):
                    for y in S[1:]:
                        v = ((1<<S[0])^(1<<y))<<(n*j)
                        u,c = reduce_by(piv,v)
                        if u:
                            return i,v
                        while c:
                            k = (c&-c).bit_length()-1
                            c ^= 1<<k
                            if k not in parent:
                                parent[k] = i,v
                                todo.append(k)
        step = find()
        if step is None:
            assert score(n,[R[i] for i in todo])<len(todo)
            return sorted(todo)
        sol.append(0)
        while step is not None:
            i,v = step
            sol[i] = v
            step = parent[i]
    assert len(basis(sol))==len(R)
    for (S,r),v in zip(R,sol):
        assert any(v==((1<<S[0])^(1<<y))<<(n*j) for j in range(r) for y in S[1:])
    return []


def classical(n):
    F = (tuple(range(1,n))+(0,),tuple(range(n-1))+(0,))
    w = (1,)+((0,)*(n-1)+(1,))*(n-2)
    R = records(n,F,w)
    assert not match(n,R)
    packed = []
    for i,(S,r) in enumerate(R):
        if i==0:
            x,j = n-2,1
        else:
            x = (i-1)%n
            s = len(S)
            assert r>=n-s+1 and {x,(x+1)%n}<=set(S)
            j = 1 if x==s-2 else n-s+1
        assert j<=r
        packed.append(((1<<x)^(1<<((x+1)%n)))<<(n*(j-1)))
    assert lib["rank"](packed)==len(w)==(n-1)**2


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for n in (2,3,4):
        total = 0
        for F in combinations(product(range(n),repeat=n),2):
            for w in lib["shortest"](n,F):
                total += 1
                assert not match(n,records(n,F,w))
        print("exhaustive",n,total,flush=True)
    for n in range(3,17):
        classical(n)
    delay = runpy.run_path(str(here/"check-delay-obstruction.py"))
    for F,chunks in (delay["timer"](),delay["binary"](1)):
        n = len(next(iter(F.values())))
        R = records(n,F,"".join(chunks))
        assert not match(n,R)
        P,T = lib["cuts"](n,F,"".join(chunks))
        I = [len("".join(chunks[:j])) for j in range(1,10)]
        low = [(R[i][0],len(set(T[i]))) for i in I]
        assert score(n,low)==8 and match(n,low)
        print("delay",n,len(R),score(n,R),score(n,[R[i] for i in I]),flush=True)
    rng = random.Random(732)
    for n in range(6,11):
        total = misses = 0
        for F in lib["samples"](n,rng):
            for w in islice(lib["shortest"](n,F),2):
                total += 1
                R = records(n,F,w)
                bad = match(n,R)
                if bad:
                    if not misses:
                        print("failure",n,F,w,bad,score(n,[R[i] for i in bad]))
                    misses += 1
        print(n,total,misses,flush=True)
        assert misses==0
