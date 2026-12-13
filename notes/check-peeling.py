from itertools import product,combinations
from collections import Counter
def compose(a,b):
    return tuple(b[i] for i in a)
def connected(R,E):
    if not R: return False
    C={min(R)}
    while True:
        D=C|{x for x,y in E if y in C}|{y for x,y in E if x in C}
        if D==C: return C==R
        C=D
def words(A,n):
    W={tuple(range(n))}
    frontier=W.copy()
    for _ in range(n):
        frontier={compose(w,a) for w in frontier for a in A}-W
        W.update(frontier)
    return W
def test(R,W,pool=None):
    if len(R)==1:return True
    E={e for e in combinations(sorted(R),2) if any(w[e[0]]==w[e[1]] for w in W)}
    if pool is not None: E=set(pool)
    if not connected(R,E): return False
    opts=[]
    for w in W:
        kills=set()
        bad=set()
        for x,y in E:
            i,j=sorted((w[x],w[y]))
            if i==j: kills.add((x,y))
            elif (i,j) not in E: bad.add((x,y))
        if kills: opts.append((kills,bad))
    S=E.copy()
    while S:
        ok=next((K for K,B in opts if K&S and B.isdisjoint(S)),None)
        if ok is None:return False
        S-=ok
    return True

def reset(A):
    R=frozenset(range(len(A[0])))
    D={R:0}
    todo=[R]
    for S in todo:
        if len(S)==1: return D[S]
        for a in A:
            T=frozenset(a[x] for x in S)
            if T not in D:
                D[T]=D[S]+1
                todo.append(T)
    return None

def run(n):
    count=0
    for A in combinations(product(range(n),repeat=n),2):
        rt=reset(A)
        if rt is None: continue
        W=words(A,n)
        assert any(len(set(a))<n and test(set(a),W) for a in A)
        assert rt<=(n-1)**2
        count+=1
    print(n,count)

def verify(A,prefix,plan):
    n=len(A[0])
    def act(word):
        w=tuple(range(n))
        for ch in word:
            w=compose(w,A['ab'.index(ch)])
        return w
    price={e:c for e,c,v in plan}
    assert len(price)==len(plan)
    R=set(act(prefix))
    assert connected(R,price)
    assert len(prefix)+sum(price.values())<=(n-1)**2
    for i,(e,c,v) in enumerate(plan):
        w=act(v)
        assert w[e[0]]==w[e[1]]
        charge=len(v)
        for (x,y),b,_ in plan[i+1:]:
            if w[x]!=w[y]:
                g=tuple(sorted((w[x],w[y])))
                charge+=max(0,price[g]-b)
        assert charge<=c

def example():
    A=((3,2,1,4,0),(3,3,4,0,2))
    verify(A,'b',[((0,2),4,'aaab'),((3,4),5,'baaab'),((0,3),6,'abaaab')])
    assert reset(A)==13
    W=words(A,5)
    fast=[(x,y) for x,y in combinations(range(5),2) if any(w[x]==w[y] for w in W)]
    R=set(A[1])
    assert len(fast)==6
    for r in range(3,len(fast)+1):
        for pool in combinations(fast,r):
            if connected(R,[e for e in pool if set(e)<=R]):
                assert not test(set(range(5)) if any(1 in e for e in pool) else R,W,pool)
    print('five-state checks passed')

if __name__=='__main__':
    if not __debug__: raise RuntimeError('enable assertions')
    for n in (2,3,4): run(n)
    for n in range(3,51):
        A=(tuple(range(1,n))+(0,),tuple(range(n-1))+(0,))
        verify(A,'b',[((i,i+1),n,'a'*(n-1-i)+'b') for i in range(n-2)])
    example()
