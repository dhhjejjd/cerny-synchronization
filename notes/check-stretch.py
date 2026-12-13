"""Finite checks for a forced initial pair segment. Python 3.10+."""
from collections import deque



def letters(m):
    # X_i=i, Y_j=m+j. Define the forward transitions directly.
    n=3*m
    a=[(i-1)%m for i in range(m)]+[m+(i-1)%(2*m) for i in range(2*m)]
    b=a.copy()
    b[0]=b[m]=m+1
    b[2]=2*m-1
    b[m+2]=m-1
    b[2*m]=n-1
    return a,b


def verify(m):
    n=3*m
    A=letters(m)
    for order in (False,True):
        adj=[set() for _ in range(n)]
        for f in A:
            for i,j in enumerate(f):
                if order:
                    i,j=j,i
                adj[i].add(j)
        seen={0}
        todo=[0]
        for i in todo:
            for j in adj[i]-seen:
                seen.add(j)
                todo.append(j)
        assert len(seen)==n

    pre=[[set() for _ in range(n)] for f in A]
    for i,f in enumerate(A):
        for x,y in enumerate(f):
            pre[i][y].add(x)
    assert [s for p in pre for s in p if len(s)>1]==[{0,m}]
    assert pre[1][1]==set()
    # Reverse BFS on forward pairs, starting with the one-step collision.
    start=(0,m)
    distances={start:1}
    todo=[start]
    for x,y in todo:
        for p in pre:
            for i in p[x]:
                for j in p[y]:
                    edge=tuple(sorted((i,j)))
                    if edge not in distances:
                        distances[edge]=distances[x,y]+1
                        todo.append(edge)
    assert len(distances)==n*(n-1)//2

    # Independently follow inverse pairs, rejecting singleton losses.
    cost={start:0}
    todo=deque([start])
    while todo:
        x,y=todo.popleft()
        for p in pre:
            S=p[x]|p[y]
            if len(S)>2:
                first=cost[x,y]+1
                todo.clear()
                break
            edge=tuple(sorted(S))
            if len(S)==2 and edge not in cost:
                cost[edge]=cost[x,y]+1
                todo.append(edge)
    assert first==n+2
    S=set(start)
    for i in [0]*(2*m-1)+[1]+[0]*(m+1)+[1]:
        assert len(S)==2
        S=set.union(*(pre[i][j] for j in S))
    assert len(S)==3

    if m<=5:
        # Exact forward image BFS on the two smallest examples.
        Q=(1<<n)-1
        D={Q:0}
        queue=[Q]
        for mask in queue:
            if mask.bit_count()==1:
                break
            for f in A:
                T=sum({1<<f[i] for i in range(n) if mask>>i&1})
                if T not in D:
                    D[T]=D[mask]+1
                    queue.append(T)
        assert mask.bit_count()==1 and D[mask]=={3:37,5:77}[m]
        print('n, pair cost, reset threshold:',n,first,D[mask])


if __name__=='__main__':
    for m in range(3,102,2):
        verify(m)
    print('Verified 50 odd parameters through 101.')
