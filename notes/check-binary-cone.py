"""Integer checks for binary expansion and the real cone obstruction."""
from itertools import combinations, product

def layers(A,limit):
    n=len(A[0])
    old={(1,)*n}
    seen=set(old)
    yield old
    for _ in range(limit):
        fresh=set()
        for v in old:
            for a in A:
                w=[0]*n
                for i,j in enumerate(a): w[j]+=v[i]
                if tuple(w) not in seen:
                    fresh.add(tuple(w))
        yield fresh
        seen.update(fresh)
        old=fresh

def binary(A,limit):
    n=len(A[0])
    todo=set(range(1,2**n-1))
    worst=[0]*n
    for t,new in enumerate(layers(A,limit)):
        for v in new:
            h=[(i,x-1) for i,x in enumerate(v) if x!=1]
            for S in list(todo):
                if sum(x for i,x in h if S>>i&1)>0:
                    todo.remove(S)
                    worst[S.bit_count()]=t
    assert not todo
    return worst[1:]

def family(m):
    n=2*m
    z=n-1
    g=[(i+1)%z for i in range(z)]+[z]
    f=[z if i<m-1 or i==z-1 else 0 for i in range(n)]
    A=[g,f]
    reset={}
    for t,new in enumerate(layers(A,3*m-1)):
        for v in new:
            if t<3*m-1: assert v[z-1]<=v[z]
            if n in v: reset[v.index(n)]=t
            elif t: assert v[z]==m and v.count(m)==2
    assert reset=={**{i:m+1+i for i in range(z)},z:m+2}
    if m<=7:
        worst=binary(A,n)
        assert worst==[2*m-k if k<m else 3*m-k for k in range(1,n)]
        assert 1+sum(worst[1:])==3*m*m-3*m+2
        print(n,worst)

def seven():
    A=[[0,6,1,4,5,3,2],[6,0,2,6,6,0,4]]
    worst=binary(A,7)
    assert max(worst)==6
    count=0
    for t,new in enumerate(layers(A,8)):
        count+=len(new)
        assert count==[1,2,4,7,12,19,32,47,68][t]
        if t<=1: assert all(v[3]==v[1] for v in new)
        if t<=7: assert all(v[3]<=v[1] for v in new)
        if t==8: assert any(v[3]>v[1] for v in new)
    print('seven',worst)

def span2(vectors):
    sub={0}
    for v in vectors:
        if v not in sub: sub|={a^v for a in sub}
    return sub

def check_spaces(A,c):
    n=len(A[0])
    full=(1<<n)-1
    masks=range(1,full)
    P=[[sum(1<<i for i,y in enumerate(a) if s>>y&1)
        for s in range(full+1)] for a in A]
    reached={x:{x} for x in masks}
    for _ in range(c):
        for x in masks:
            reached[x]|={row[y] for row in P for y in reached[x]}
    tested=0
    for k in range(1,n):
        U={x for x in masks if x.bit_count()==k and
           max(y.bit_count() for y in reached[x])==k}
        V=span2(U)
        D=[span2(x for x in U if row[x].bit_count()<k) for row in P]
        actual=U
        while True:
            assert actual<=V
            if not U&V: break
            new=V.copy()
            for row,loss in zip(P,D):
                new={x for x in new if any(row[x^y] in V for y in loss)}
            if new==V: break
            tested+=1
            for x in actual:
                reached[x]|={row[y] for row in P for y in reached[x]}
            actual={x for x in actual if max(y.bit_count() for y in reached[x])==k}
            V=new
    return tested

if __name__=='__main__':
    for m in range(2,41): family(m)
    seven()
    for n in (2,3,4):
        for c in (1,2):
            print('strict drops',n,c,sum(check_spaces(A,c) for A in
                 combinations(product(range(n),repeat=n),2)))
