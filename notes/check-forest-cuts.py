"""Deterministic sufficient certificates for all cuts, Python 3."""
from pathlib import Path
from itertools import combinations, product, islice
import runpy, random
lib=runpy.run_path(str(Path(__file__).with_name("check-shortest-cuts.py")))
cuts,shortest,rank=(lib[k] for k in ("cuts","shortest","rank"))

def data(n,fs,w):
    P,T=cuts(n,fs,w)
    result=[]
    for i in range(1,len(w)):
        S=sorted(set(P[i]))
        t=T[i]
        blocks={}
        for x in range(n):
            if t[x]!=t[S[0]]:
                blocks.setdefault(t[x],[]).append(x)
        result.append((S,list(blocks.values())))
    return result

def greedy(n,D,order):
    pos={x:i for i,x in enumerate(order)}
    groups=[list(range(n)) for _ in range(n)]
    cert=[]
    for i in reversed(range(len(D))):
        S,blocks=D[i]
        for F in sorted(blocks,key=lambda f:min(pos[x] for x in f),reverse=True):
            b=min(F,key=pos.get)
            g=groups[b]
            x=S[0]
            y=next((a for a in S if g[a]!=g[x]),None)
            if y is not None:
                groups[b]=[g[x] if c==g[y] else c for c in g]
                cert.append((i,x,y,F))
                break
        else:
            return None
    return cert

def check(n,D,cert,order):
    assert sorted(i for i,*_ in cert)==list(range(len(D)))
    seen=[[] for _ in range(n)]
    for i,x,y,F in cert:
        S,blocks=D[i]
        assert x in S and y in S and x!=y and F in blocks and set(S).isdisjoint(F)
        b=next(a for a in order if a in F)
        seen[b].append([int(a==x)-int(a==y) for a in range(n)])
    assert all(rank(rows)==len(rows) for rows in seen)

def augment(n,D,order):
    pos={x:i for i,x in enumerate(order)}
    sol={}
    for start in reversed(range(len(D))):
        graph=[[[] for _ in range(n)] for _ in range(n)]
        for i,(x,y,F) in sol.items():
            b=min(F,key=pos.get)
            graph[b][x].append((y,i))
            graph[b][y].append((x,i))
        queue=[start]
        prev={start:None}
        def search():
            for i in queue:
                S,blocks=D[i]
                x=S[0]
                for F in blocks:
                    b=min(F,key=pos.get)
                    path={x:[]}
                    todo=[x]
                    for a in todo:
                        for v,j in graph[b][a]:
                            if v not in path:
                                path[v]=path[a]+[j]
                                todo.append(v)
                    for y in S[1:]:
                        if y not in path:
                            return i,(x,y,F)
                        for j in path[y]:
                            if j not in prev:
                                prev[j]=i,(x,y,F)
                                queue.append(j)
            return None
        ans=search()
        if ans is None:
            # The reached cuts have too little total graphic rank.
            groups=[list(range(n)) for _ in range(n)]
            r=0
            for i in queue:
                S,blocks=D[i]
                for F in blocks:
                    b=min(F,key=pos.get)
                    for y in S[1:]:
                        g=groups[b]
                        if g[y]!=g[S[0]]:
                            r+=1
                            groups[b]=[g[S[0]] if t==g[y] else t for t in g]
            assert r==len(queue)-1
            return None
        while ans is not None:
            i,edge=ans
            sol[i]=edge
            ans=prev[i]
    return [(i,*e) for i,e in sol.items()]

def test(n,fs,w):
    D=data(n,fs,w)
    rng=random.Random(31)
    order=list(range(n))
    for j in range(12):
        cert=greedy(n,D,order)
        if cert is None:
            cert=augment(n,D,order)
        if cert is not None:
            check(n,D,cert,order)
            return int(j>0)
        rng.shuffle(order)
    return 2

if __name__=="__main__":
    fs=((0,2,1,1),(2,1,3,0))
    w=(0,1,0,1,1,0,1,0)
    assert w==next(shortest(4,fs))
    D=data(4,fs,w)
    assert augment(4,D,range(4)) is None
    order=(1,2,3,0)
    check(4,D,augment(4,D,order),order)
    for n in range(3,21):
        fs=(tuple((i+1)%n for i in range(n)),tuple(range(n-1))+(0,))
        w=(1,)+((0,)*(n-1)+(1,))*(n-2)
        assert test(n,fs,w)==0
    rng=random.Random(732)
    for n in (2,3,4,6,7,8,9,10):
        counts=[0,0,0]
        seq=combinations(product(range(n),repeat=n),2) if n<=4 else lib["samples"](n,rng)
        for fs in seq:
            for w in islice(shortest(n,fs),None if n<=4 else 2):
                j=test(n,fs,w)
                counts[j]+=1
                if j==2 and counts[j]==1:print("miss",n,fs,w)
        print(n,counts,flush=True)
