"""Check triangular tight representatives and the reserve test. Python 3.10+."""
from itertools import combinations, islice
from pathlib import Path
from collections import Counter
import runpy
import random

here = Path(__file__).parent
old = runpy.run_path(str(here/"check-row-reserve.py"))
rank, distances, cuts, shortest = (old[k] for k in ("rank","distances","cuts","shortest"))
samples = old["lib"]["old"]["lib"]["samples"]


def data(n, fs, word, d):
    P,T = cuts(n,fs,word)
    H,J = [],{}
    for i in range(1,len(word)):
        S = sorted(set(P[i]))
        e = next((p for p in combinations(S,2) if d[p]==len(word)-i), None)
        if e is not None:
            H.append((i,e))
        else:
            J[i] = S
    return T,H,J


def certify(scores):
    return all(s>=k for k,s in enumerate(sorted(scores),1))


def scores(n,T,H,J):
    D = [(len(S)-1)*(len(set(T[i]))-1) for i,S in J.items()]
    b = len(set(T[1]))-1
    endpoint = max((max(Counter(T[1]).values())-1)*b, (n-1)*b-len(H))
    return certify(D), certify(D+[endpoint])


def verify(n,T,H,J,order):
    # A row is a binary covector in coordinates e_j - e_0.
    pos = {x:i for i,x in enumerate(order)}
    edges = [(i,*sorted(e,key=pos.get,reverse=True)) for i,e in H]
    edges.sort(key=lambda t:(-pos[t[1]],t[0]))

    def vec(x,y,f):
        if f&1:
            f ^= (1<<n)-1
        return (f<<(n*x)) ^ (f<<(n*y))

    def tests(v):
        return sum((((v>>(n*x+y))^(v>>(n*x+x)))&1)<<j
                   for j,(_,x,y) in enumerate(edges))

    tight = []
    for j,(i,x,y) in enumerate(edges):
        def outside(t):
            return sum(1<<z for z in range(n) if T[t][z]!=T[t][x])
        v = vec(x,y,outside(i)^outside(i+1))
        assert tests(v) & ((2<<j)-1) == 1<<j
        tight.append(v)

    groups = {}
    for i,S in J.items():
        groups[i] = [vec(S[0],x,sum(1<<z for z in range(n) if T[i][z]==a))
                     for x in S[1:] for a in set(T[i])-{T[i][S[0]]}]
    lists = [[v] for v in tight]
    for i,S in [(0,list(range(n))),*J.items()]:
        lists.append([vec(S[0],x,sum(1<<z for z in range(n) if t[z]==a))
                      for t in ((T[i+1],T[i]) if i else (T[1],))
                      for x in S[1:] for a in sorted(set(t)-{t[S[0]]})])
    old["lib"]["representatives"](lists)

    def check(indices):
        A = [v for i in indices for v in groups[i]]
        loss = rank(map(tests,A))
        assert rank(tight+A)>=len(H)+rank(A)-loss
        if all(set(order[:len(J[i])])==set(J[i]) for i in indices):
            assert loss==0

    check(list(J))
    if len(J)<=6:
        for size in range(1,len(J)):
            for indices in combinations(J,size):
                check(indices)



def special(n,F,w):
    T,H,J = data(n,F,w,distances(n,F))
    orders = {tuple(range(n))}
    for S in J.values():
        orders.add(tuple(S+sorted(set(range(n))-set(S))))
    for order in sorted(orders):
        verify(n,T,H,J,order)
    print(n,len(w),len(H),len(J),len(orders),scores(n,T,H,J),flush=True)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    rng = random.Random(732)
    for n in range(6,11):
        count = Counter()
        for fs in samples(n,rng):
            d = None
            for w in islice(shortest(n,fs),2):
                if d is None:
                    d = distances(n,fs)
                T,H,J = data(n,fs,w,d)
                a,b = scores(n,T,H,J)
                count.update(words=1,internal=int(a),endpoint=int(b))
                verify(n,T,H,J,list(range(n)))
                count["full"] += 1
        print(n,count,flush=True)
    for n in (5,8,13):
        special(n,(tuple(range(1,n))+(0,),tuple(range(n-1))+(0,)),
                (1,)+((0,)*(n-1)+(1,))*(n-2))
    delay = runpy.run_path(str(here/"check-delay-obstruction.py"))
    for F,chunks in (delay["timer"](),delay["binary"](1)):
        special(len(next(iter(F.values()))),tuple(F.values()),
                tuple(list(F).index(c) for c in "".join(chunks)))


