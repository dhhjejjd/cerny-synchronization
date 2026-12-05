"""Independent BFS certification, Python 3.10+, no dependencies."""
from collections import deque
from itertools import product
from random import Random
import json

def forward(start, maps):
    start = frozenset(start)
    paths = {start: ""}
    todo = deque([start])
    while todo:
        s = todo.popleft()
        for letter, f in zip("ab", maps):
            t = frozenset(f[q] for q in s)
            if t not in paths:
                paths[t] = paths[s] + letter
                todo.append(t)
    return paths

def reverse(maps):
    n = len(maps[0])
    pred = [[] for _ in range(1 << n)]
    for mask in range(1, 1 << n):
        for f in maps:
            image = 0
            for i in range(n):
                if mask & (1 << i):
                    image |= 1 << f[i]
            pred[image].append(mask)
    dist = {1 << i:0 for i in range(n)}
    todo = deque(dist)
    while todo:
        s = todo.popleft()
        for t in pred[s]:
            if t not in dist:
                dist[t] = dist[s] + 1
                todo.append(t)
    return dist

def audit(a,b):
    n = len(a)
    maps = (a,b)
    d = reverse(maps)
    def cost(s):
        return d[sum(1 << i for i in set(s))]
    for label,start in [('Q',range(n)),('Qa',a),('Qb',b)]:
        paths = forward(start,maps)
        word = min((w for s,w in paths.items() if len(s)==1), key=len)
        assert len(word)==cost(start)
        print(label,sorted(set(start)),len(word),word)
        if label=='Qa':
            pairs = [(len(w),cost(s),sorted(s),w) for s,w in paths.items() if len(s)==2]
            best = min(x+y for x,y,*_ in pairs)
            print('earliest pair',min(pairs),'optimal pairs',
                  [p for p in pairs if sum(p[:2])==best])
    print('distance certificate, masks 1..2^n-1',
          json.dumps([d[s] for s in range(1,1<<n)]))

def scan(n):
    fs=list(product(range(n),repeat=n))
    best=checked=0
    for i,a in enumerate(fs):
        for b in fs[i:]:
            d=reverse((a,b))
            L=d.get((1<<n)-1)
            if L is None:
                continue
            checked+=1
            best=max(best,L)
            assert L<=(n-1)**2
            if 'counterexample' in locals():
                continue
            for start in [range(n),a,b]:
                if len(set(start))<=2:
                    continue
                paths=forward(start,(a,b))
                rows=[(len(w),d[sum(1<<q for q in s)],sorted(s)) for s,w in paths.items() if len(s)<=2]
                first=min(row[0] for row in rows)
                early=min(x+y for x,y,_ in rows if x==first)
                true=d[sum(1<<q for q in set(start))]
                if early>true:
                    counterexample=(a,b,sorted(set(start)),first,early,true,rows)
                    break
    print('exhaustive',n,checked,best,'earliest-pair counterexample',locals().get('counterexample'))

if __name__=='__main__':
    audit((4,1,2,1,0,0),(0,4,3,5,2,3))
    audit((5,3,5,4,1,0,0),(1,6,0,4,3,2,1))
    for n in (2,3,4):
        scan(n)
    rng=Random(1729)
    for trial in range(100000):
        n=5
        a,b=(tuple(rng.randrange(n) for _ in range(n)) for _ in range(2))
        if not 2<len(set(a))<len(set(b))<n:
            continue
        h=reverse((a,b))
        A=sum(1<<q for q in set(a))
        B=sum(1<<q for q in set(b))
        if A not in h or B not in h or h[A]!=h[B]+1:
            continue
        paths=forward(a,(a,b))
        options=sorted((len(w),h[sum(1<<q for q in t)],sorted(t),w)
                       for t,w in paths.items() if len(t)<=2)
        first=options[0][0]
        if min(x+y for x,y,*_ in options if x==first)>h[A]:
            print('delta-one earliest-pair failure',trial,a,b,h[A], options)
            break
