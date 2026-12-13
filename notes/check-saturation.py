"""Python 3.10+. Field-independent bounds on the six-state example."""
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
    def move(D,paid,certify=False):
        result=set(D)
        for L in layers.values():
            remaining=L-D
            U=frozenset(x for x in remaining if not D.intersection(P[x]))
            N=remaining-(U if paid else closure(U))
            if certify and not paid:
                assert unit_separator(U,N)
            result.update(N)
        return frozenset(result)

    start=frozenset([Q])
    D=start
    cost=0
    while not D&goals:
        X=move(D,False)
        if X==D:
            X=move(D,True)
            cost+=1
        assert X!=D
        D=X
    assert cost==7

    # All schedules of bounded length modulo superset dominance.
    states={start:0}
    for r in range(27):
        wins=[v for D,v in states.items() if D&goals]
        if r<24:
            assert not wins
        else:
            assert min(wins)==[11,8,7][r-24]
            print('rank',r,'cost',min(wins))
        todo={}
        for D,v in states.items():
            for paid in (False,True):
                X=move(D,paid)
                todo[X]=min(todo.get(X,100),v+paid)
        states={}
        for X in sorted(todo,key=lambda x:(todo[x],-len(x))):
            if not any(X<=Y for Y in states):
                states[X]=todo[X]

    for s,cost in zip(['AAAPPAAPPPPPPAAAAAPPPAAA',
                       'AAAPPAAAAAAPPPPAAAPPAAAAA',
                       'AAAPPAAAAAAPPAAPAAAPPAAAAA'],[11,8,7]):
        assert len(s)=={11:24,8:25,7:26}[cost] and s.count('P')==cost
        D=start
        for c in s:
            D=move(D,c=='P',True)
        assert D&goals


def classical(n):
    Q,P,goals,layers = graph([tuple(range(1,n))+(0,),tuple(range(n-1))+(0,)])

    def rank(U):
        piv={}
        for x in U:
            x|=1<<n
            while x:
                j=x.bit_length()-1
                if j not in piv:
                    piv[j]=x
                    break
                x^=piv[j]
        return len(piv)

    D={Q}
    paid=0
    for k in range(n-1,1,-1):
        for t in range(1,n+1):
            assert not D&goals
            R={x for L in layers.values() for x in L-D if D.intersection(P[x])}
            if t<min(k,n-k):
                assert all(rank(L-D-R)==n for j,L in layers.items() if j<=k)
                paid+=1
                D.update(R)
            else:
                # Relax free moves within this phase to all ready k-sets.
                D.update(R&layers[k])
        assert layers[k]<=D
    assert D&goals and paid==n*n//4-n+1
    print('classical',n,paid)


if __name__=='__main__':
    six()
    for n in range(3,15):
        classical(n)
