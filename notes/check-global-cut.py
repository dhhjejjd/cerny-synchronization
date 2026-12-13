"""Python 3.10+, exact subset checks, no dependencies."""
from itertools import product,permutations,combinations
from collections import Counter

def pull(f):
    return [sum(1<<i for i,j in enumerate(f) if s>>j&1) for s in range(1<<len(f))]

def setup(n):
    F=(1<<n)-1
    layers=[[s for s in range(F) if s.bit_count()==k] for k in range(2,n)]
    all_edges=list(permutations(range(n),2))
    cycles=[list(zip((0,)+p,p+(0,))) for p in permutations(range(1,n))]
    def tickets(edges,pattern=1):
        return [frozenset(s for s in layer if 2*(s>>x&1)+(s>>y&1)==pattern)
                for layer in layers for x,y in edges]
    return F,set().union(*layers),tickets(all_edges),[tickets(E) for E in cycles],tickets

def certify(n,data,P,T=None,monotone=False):
    F,U=data[:2]
    goals={p[1<<x] for p in P for x in range(n)}
    done={F}
    if F in goals: return 1
    for i in range(1,len(U)+1):
        live=U-done
        ok={s for s in live if any(p[s] in done and
                (not monotone or p[s].bit_count()>=s.bit_count()) for p in P)}
        if T is not None:
            allowed=done|ok
            ok=set().union(*(t for t in T if t<=allowed))-done
        if not ok:return 0
        done.update(ok)
        if goals&done:
            if T is not None: assert i<=len(T)
            return i+1
    return 0

def linear(n,data,P,T):
    F,U=data[:2]
    goals={p[1<<x] for p in P for x in range(n)}
    done={F}
    vec={s:sum(1<<i for i,t in enumerate(T) if s in t) for s in U}
    def span(S):
        W={0}
        for s in S:
            if vec[s] not in W: W|={x^vec[s] for x in W}
        return W
    if F in goals:return 1
    for i in range(1,len(T)+1):
        live=U-done
        W=span(s for s in live if all(p[s] not in done for p in P))
        add={s for s in live if vec[s] not in W}
        if not add:return 0
        assert len(span(live))>len(span(live-add))
        done.update(add)
        if goals&done:return i+1
    return 0

def exact(P,n):
    # Forward image BFS, independent of the certificate.
    F=(1<<n)-1
    seen=front={F}
    for t in range(1,F+1):
        front={sum(1<<i for i in range(n) if p[1<<i]&s)
               for s in front for p in P}-seen
        if not front:return 0
        if any(x.bit_count()==1 for x in front):return t
        seen=seen|front

def strong(P,n):
    for i in range(n):
        s=1<<i
        for _ in range(n):s|=P[0][s]|P[1][s]
        if s!=(1<<n)-1:return False
    return True

def census(n):
    data=setup(n)
    F,U,allT,cycles,tickets=data
    C=Counter()
    for P in combinations([pull(f) for f in product(range(n),repeat=n)],2):
        if not strong(P,n):continue
        rt=exact(P,n)
        if not rt:continue
        C['total']+=1
        assert certify(n,data,P)==rt
        monotone=certify(n,data,P,monotone=True)
        if not monotone:C['requires loss']+=1
        c=next((r for T in cycles if (r:=certify(n,data,P,T))),0)
        if c:
            assert rt<=c<=(n-1)**2
            C['cycle']+=1
            if not monotone:C['cycle with forced loss']+=1
        else:
            q=next((z for T in cycles if (z:=linear(n,data,P,T))),0)
            if q:
                C['linear recovery']+=1
                assert rt<=q<=(n-1)**2
            if not certify(n,data,P,allT):C['all directed fail']+=1
            # Replace just the size-two layer by a star of inclusion pairs.
            if n==4:
                for x in range(n):
                    star=tickets([(x,y) for y in range(n) if y!=x],3)[:n-1]
                    T=star+cycles[0][n:]
                    r=certify(n,data,P,T)
                    if r:
                        assert rt<=r<=(n-1)**2
                        C['star recovery']+=1
                        break
                for pairs in combinations([s for s in U if s.bit_count()==2],4):
                    T=[{s} for s in pairs]+cycles[0][n:]
                    r=certify(n,data,P,T)
                    if r:
                        assert rt<=r<=(n-1)**2
                        C['four pair recovery']+=1
                        break
    print(n,C)

def family(n):
    F=(1<<n)-1
    z=n-1
    a=pull([0]*z+[z])
    b=pull([z]+list(range(2,n))+[1])
    P=[a,b]
    c=[(i,(i+1)%n) for i in range(n)]
    U={s for s in range(F) if s.bit_count()>=2}
    T=[frozenset(s for s in U if s.bit_count()==k and not s>>x&1 and s>>y&1)
       for k in range(2,n) for x,y in c]
    assert exact(P,n)==certify(n,(F,U),P,T)==4
    assert not certify(n,(F,U),P,monotone=True)
    Q=[pull([0 if i==z else i for i in range(n)]),pull([(i+1)%n for i in range(n)])]
    assert exact(Q,n)==certify(n,(F,U),Q,T)==(n-1)**2

if __name__=='__main__':
    for n in (3,4):census(n)
    for n in range(4,12):family(n)
    print('both families verified')
