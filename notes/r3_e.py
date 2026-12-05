"""Eight-state macro budget (under minimality) and seeded exact DFA search."""
from collections import deque, Counter
from itertools import combinations_with_replacement
from math import comb
from random import Random

def budget(s):
    n=sum(s); m=len(s); k=8
    def cost(h):
        return min(n-7,m-1+max(m-1,n-7-h*(m-1)))
    discount=max(0,sum(sum(comb((v+i)//k,2) for i in range(k)) for v in s)-m+1)
    edges=[]
    for j in range(2,9):
        edges.extend([((j,'X'),(j,'A'),0),((j,'A'),(j,'X'),m-1)])
        edges.append(((j,'A'),(j-1,'A'),sum(comb(v-j+2,2) for v in s)-discount))
        edges.append(((j,'X'),(j-1,'X'),comb(k-j+2,2)*cost(j-1)))
        for h in range(1,j):
            d=k-h
            num=49 if h==1 else d*d if d<=3 else comb(d+2,3)
            edges.append(((j,'X'),(h,'X'),num*cost(h)))
    D={(8,'X'):0}
    for _ in range(16):
        for u,v,w in edges:
            if u in D: D[v]=min(D.get(v,10**9),D[u]+w)
    return min((m-1)**2+sum(comb(v+1,3) for v in s),
               m*(m-1)+min(D[1,'X'],D[1,'A']))

def shortest(maps,start):
    queue=deque([start]); paths={start:''}
    while queue:
        s=queue.popleft()
        if len(s)==1:return paths[s]
        for i,f in enumerate(maps):
            t=frozenset(f[q] for q in s)
            if t not in paths:
                paths[t]=paths[s]+chr(97+i);queue.append(t)

def sample(s,rng):
    blocks=[]; n=0
    for z in s: blocks.append(range(n,n+z));n+=z
    # A quotient cycle and a quotient constant guarantee SC only on quotient.
    maps=[tuple(rng.choice(blocks[(i+1)%len(s)]) for i,B in enumerate(blocks) for q in B),
          tuple(rng.choice(blocks[0]) for q in range(n))]
    # A third letter cycles within every block, guaranteeing SC on all states.
    maps.append(tuple(B[(q-B.start+1)%len(B)] for B in blocks for q in B))
    w=shortest(maps,frozenset(range(n)))
    return maps,w

def slow_lift(s):
    # Project both blocks to C8, while preserving the two blocks under a,b.
    fibers=[list(range(8+i,8+s,8)) for i in range(8)]
    maps=[[],[],[],[]]
    for q in range(8+s):
        i=q%8
        local=lambda j:j if q<8 else fibers[j][0]
        maps[0].append(local((i+1)%8))
        maps[1].append(local(0 if i==7 else i))
        maps[2].append(i)
        f=fibers[i]
        maps[3].append(f[0] if q<8 else f[(f.index(q)+1)%len(f)])
    return maps

if __name__=='__main__':
    rng=Random(20261203); gaps=[]
    for m in (2,3):
        tested=0
        for rest in combinations_with_replacement(range(8,36),m-1):
            s=(8,)+rest;n=sum(s)
            if n>43:continue
            tested+=1
            deficit=budget(s)-(n-1)**2
            if deficit>0:gaps.append((s,deficit))
        print('tested',m,tested)
    print('gaps',gaps)
    best=0;counts=Counter()
    for s,_ in gaps:
        for _ in range(20):
            maps,w=sample(s,rng); counts['tested']+=1
            if w is None:continue
            counts['sync']+=1
            if len(w)>best: best=len(w);witness=(s,maps,w)
            assert len(w)<=(sum(s)-1)**2,(s,maps,w)
    print(counts,'max length',best,'witness',witness)
    for (k,s),_ in gaps:
        maps=slow_lift(s); w=shortest(maps,frozenset(range(8+s)))
        assert len(w)==50
    print('21 slow four-letter lifts, all exact L=50, last verified word',w)
    for maps in [((1,2,3,0),(0,1,2,0)),((0,0,1,3),(3,1,3,2)),
                 ((4,0,2,2,0),(0,3,4,0,1))]:
        print('regression',maps,shortest(maps,frozenset(range(len(maps[0])))))
