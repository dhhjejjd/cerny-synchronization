"""Python 3.10+, exact BFS and complete local truth table."""
from itertools import combinations,product

A={'a':(1,3,4,0,5,2),'b':(2,2,1,3,4,5)}
Q=tuple(range(6))

def act(X,w):
    for c in w:
        X=tuple(A[c][i] for i in X)
    return X

def shortest(S):
    layer={S:['']}
    seen={S}
    while layer:
        ans=[w for X,words in layer.items() if len(X)==1 for w in words]
        if ans: return sorted(ans)
        nxt={}
        for X,words in layer.items():
            for c in A:
                Y=tuple(sorted(set(act(X,c))))
                if Y not in seen:
                    nxt.setdefault(Y,[]).extend(w+c for w in words)
        seen.update(nxt)
        layer=nxt
    raise AssertionError('not mergeable')

def stages(w):
    X=Q
    start=0
    drops=[]
    for i in range(1,len(w)+1):
        Y=act(X,w[start:i])
        if len(set(Y))<len(X):
            hits=[(x,y) for x,y in combinations(X,2) if act((x,),w[start:i])==act((y,),w[start:i])]
            assert len(hits)==1
            drops.append((w[start:i],hits[0]))
            X=tuple(sorted(set(Y)))
            start=i
    return drops

prefix=[('b',(0,1)),('aab',(1,3)),('ababaab',(4,5))]
paths=[prefix+[('babaab',(2,5)),('aababaab',(2,4))],
       prefix+[('bababaab',(4,5)),('babaab',(2,5))]]
P=('13','45','25','24','15')
price=dict(zip(P,(4,7,6,8,6)))
rules=dict(zip(P,('aab','ababaab','babaab','aababaab')))
def ok(S):
    a,b,c,d,e=(p in S for p in P)
    return not (a and b or b and c or e and not (a or b) or
                a and e and not d or a and d and not c)

def cost(S):
    return sum(price[p] for p in S)

def check():
    words=shortest(Q)
    assert sorted(map(stages,words))==sorted(paths)
    print('shortest words',words)
    assert len(shortest((2,4))[0])==8
    R=tuple(sorted(set(act(Q,'b'))))
    pre=[p for p in combinations(R,2) if sorted(act(p,'aabababaab'))==[2,5]]
    assert pre==[(2,4),(4,5)]
    assert [len(shortest(p)[0]) for p in pre]==[8,7]
    initial={'13','15','24','25'}
    assert ok(initial) and cost(initial)==24
    seen={R[0]}
    for _ in R:
        for p in initial:
            edge=set(map(int,p))
            if seen & edge: seen.update(edge)
    assert seen==set(R)
    count=0
    for bits in product((0,1),repeat=5):
        S={p for p,b in zip(P,bits) if b}
        if not ok(S) or not S: continue
        count+=1
        w=rules[next(p for p in P if p in S)]
        T=set()
        for p in S:
            x,y=sorted(act(tuple(map(int,p)),w))
            if x!=y:T.add(str(x)+str(y))
        assert T<=set(P) and ok(T)
        assert cost(S)-cost(T)>=len(w)
    print('allowed nonempty sets',count)

if __name__=='__main__':
    if not __debug__: raise RuntimeError('enable assertions')
    check()


def obstructions():
    R=tuple(sorted(set(act(Q,'b'))))
    dist={p:len(shortest(p)[0]) for p in combinations(Q,2)}
    trees=[]
    for T in combinations(combinations(R,2),4):
        C={R[0]}
        for _ in range(4):
            for e in T:
                if C.intersection(e): C.update(e)
        if len(C)==5: trees.append(T)
    assert len(trees)==125
    total=0
    for full in shortest(Q):
        w=full[1:]
        drops=[]
        S=R
        for i,c in enumerate(w,1):
            U=tuple(sorted(set(act(S,c))))
            if len(U)<len(S): drops.append(i)
            S=U
        assert len(drops)==4 and drops[-1]==24
        for cuts in product(*(range(x,y) for x,y in zip(drops,drops[1:]))):
            limits=(0,)+cuts+(24,)
            parts=[w[x:y] for x,y in zip(limits,limits[1:])]
            maps=[{e:tuple(sorted(act(e,v))) for e in dist} for v in parts]
            for T in trees:
                total+=1
                price=dist.copy()
                chosen={}
                for j,(v,im) in enumerate(zip(parts,maps)):
                    if sum(price[e] for e in T)>24-limits[j]: break
                    kill=[e for e in T if im[e][0]==im[e][1]]
                    if len(kill)!=1: break
                    e=kill[0]
                    if chosen.setdefault(e,v)!=v: break
                    for f in T:
                        if f!=e: price[im[f]]=max(price[im[f]],price[f])
                    T=tuple(im[f] for f in T if f!=e)
                else: raise AssertionError((w,cuts,T))
    print('tree and cut cases excluded',total)

if __name__=='__main__':
    obstructions()

