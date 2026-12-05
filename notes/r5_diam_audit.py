"""Burnside orbit count and ordinary BFS on subdivided weighted graphs."""
from pathlib import Path
from collections import Counter,deque
from math import factorial,prod

def partitions(n,m=1):
    if not n:
        yield ()
    for x in range(m,n+1):
        for t in partitions(n-x,x):
            yield (x,)+t

def classes(n):
    return sum(prod(i**v*factorial(v) for i,v in Counter(p).items()) for p in partitions(n))

def diam(a,b,weights):
    vertices=[frozenset(i for i in range(9) if s>>i&1) for s in range(512)]
    edges={}
    for s in vertices:
        edges[s]=[]
        for i,(f,w) in enumerate(zip([a,b],weights)):
            t=frozenset(f[x] for x in s)
            if w==1:
                edges[s].append(t)
            else:
                edges[s].append((s,i))
                edges[s,i]=[t]
    best=0
    for s in vertices:
        d={s:0};q=deque([s])
        while q:
            v=q.popleft()
            for u in edges[v]:
                if u not in d:
                    d[u]=d[v]+1;q.append(u)
        best=max(best,max(d[v] for v in d if isinstance(v,frozenset)))
    return best

if __name__=='__main__':
    print('Burnside', [classes(c)*classes(9-c) for c in range(1,5)])
    records={}
    for row in Path(__file__).with_name('r5_diam22.txt').read_text().splitlines():
        if not row.startswith('record '):
            continue
        _,c,d,e,a,b=row.split()
        for price,value in [((1,2),int(d)),((2,2),int(e))]:
            k=c,price
            if k not in records or value>records[k][0]:
                records[k]=value,a,b
    for (cut,weights),(value,a,b) in records.items():
        verified=diam(tuple(map(int,a)),tuple(map(int,b)),weights)
        print(cut,weights,a,b,verified)
        assert verified==value
