"""Python 3.10+. Exact sharing tradeoff. Graph and closure routines from check-saturation.py."""
from functools import lru_cache
from itertools import product


def graph(letters):
    n = len(letters[0])
    Q = (1<<n)-1
    P = [set(sum(1<<i for i,j in enumerate(f) if x>>j&1)
             for f in letters) for x in range(Q+1)]
    goals = set().union(*(P[1<<i] for i in range(n)))
    layers = {k: frozenset(x for x in range(1,Q) if x.bit_count()==k)
              for k in range(2,n)}
    return Q,P,goals,layers


def six():
    Q,P,goals,layers = graph([(1,3,4,0,5,2),(2,2,1,3,4,5)])

    @lru_cache(None)
    def closure(U):
        # Each new row is x+y-z over the integers, including constants.
        while True:
            V = U.union(x^y^z for x in U for y in U for z in U
                        if not (x&y)&~z and not z&~(x|y))
            if V==U:
                return V
            U=V

    def unit_separator(U,N):
        if not U or not N:
            return True
        for b in product((-1,0,1),repeat=6):
            def dot(x):
                return sum(b[i] for i in range(6) if x>>i&1)
            o=dot(next(iter(U)))
            if (all(dot(x)==o for x in U) and
                    all(abs(dot(x)-o)==1 for x in N)):
                return True
        return False


    @lru_cache(None)
    def move(D,k,paid,mixed,verify=False):
        result=set(D)
        for j,L in layers.items():
            if j!=k and not mixed:
                continue
            remaining=L-D
            U=frozenset(x for x in remaining if not D.intersection(P[x]))
            N=remaining-(U if paid else closure(U))
            if verify and not paid:
                assert unit_separator(U,N)
            result.update(N)
        return frozenset(result)

    # Exact distances to Q through tracked masks.
    dist={Q:0}
    for i in range(1,1<<6):
        fresh={x for L in layers.values() for x in L
               if x not in dist and P[x].intersection(dist)}
        if not fresh:
            break
        dist.update(dict.fromkeys(fresh,i))
    assert goals.intersection(dist)=={3} and dist[3]==24

    def paths(x):
        if x==Q:
            yield ()
            return
        for y in sorted(P[x]):
            if dist.get(y,-1)==dist[x]-1:
                for p in paths(y):
                    yield p+(x,)

    answers={
        '555445544433333322222222':[
            'AAAPPAAPPPPPPPPPPPPPPAAA','AAAPPAApPPpPPPPAPPPAAAAA'],
        '555445544433344333222222':[
            'AAAPPAAPPPPPPAAPPAPPPAAA','AAAPPAApPPpPPAAAAAPPPAAA']}
    chains=list(paths(3))
    assert len(chains)==2
    for chain in chains:
        sizes=''.join(str(x.bit_count()) for x in chain)
        words=answers.pop(sizes)
        start=frozenset({Q})
        states={(start,0):0}
        for x in chain:
            todo={}
            for (D,c),b in states.items():
                for mixed,paid in product((False,True),repeat=2):
                    X=move(D,x.bit_count(),paid,mixed)
                    if x not in X:
                        continue
                    key=X,c+mixed
                    todo[key]=min(todo.get(key,25),b+paid)
            states=todo
        mins=[min(v for (X,c),v in states.items() if c<=j)
              for j in range(25)]
        print(sizes,[sizes.count(str(i)) for i in range(2,6)],mins[:3])
        assert mins[0]==mins[1] and len(set(mins[2:]))==1
        for word,limit in zip(words,(0,2)):
            assert len(word)==24 and word.upper().count('P')==mins[limit]
            assert sum(ch.islower() for ch in word)==limit
            D=start
            for x,ch in zip(chain,word):
                prior=D
                D=move(D,x.bit_count(),ch.upper()=='P',ch.islower(),True)
                assert x in D
                if ch.islower():
                    assert D-prior=={8:{31,46,53,58},11:{22,39,52}}[chain.index(x)+1]
            assert 3 in D
    assert not answers


if __name__=='__main__':
    six()
