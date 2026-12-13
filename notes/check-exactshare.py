"""Check the two-window path argument independently on small inverse graphs."""
from collections import deque


def check(n):
    full = (1 << n)-1

    def rotate(x, i):
        return ((x << i) & full) | (x >> (n-i))

    def pull(x):
        return rotate(x, n-1), (x & ~1) | ((x >> 1) & 1)

    back = [[] for _ in range(full+1)]
    for x in range(full+1):
        for y in pull(x):
            back[y].append(x)
    dist = {full: 0}
    q = deque([full])
    while q:
        y = q.popleft()
        for x in back[y]:
            if x not in dist:
                dist[x] = dist[y]+1
                q.append(x)

    def a(k):
        return min(k,n-k)-1 if k < n else 0

    def interval(k, i):
        return rotate((1 << k)-1, i % n)

    def hole(k, i, r):
        return interval(k+1, i) ^ (1 << ((i+r) % n))

    # Dynamic programming over arbitrary timed paths. At time z allow
    # a wait or an inverse step. Count mandatory paid steps outside
    # the first e slots in phase k+1 and the first a(k+2) in k+2.
    def path_cost(k, e, T, targets):
        start = max(1,T-2*n)
        choices = [x for x in dist if x.bit_count() in (k,k+1)]
        cost = {x:0 for x in choices if dist[x]<start}
        inf = 10*n
        for z in range(start,T+a(k)):
            nxt = cost.copy()
            for x in choices:
                w = int((x.bit_count()==k and T-n+e <= z < T) or
                        (x.bit_count()==k+1 and T-2*n+a(k+2) <= z < T-n))
                for y in pull(x):
                    v = (cost.get(y,inf) if y.bit_count() in (k,k+1)
                         else 0 if dist.get(y,inf*inf)<z else inf)
                    nxt[x] = min(nxt.get(x,inf),v+w)
            cost = nxt
            t = z-T+1
            for x in targets.get(t,[]):
                assert cost[x] >= a(k)-(t-1)+1, (n,k,e,t,x,cost[x])
                if e == 0:
                    assert cost[x] >= a(k)+1

    # Check both payment alternatives using the forced prefix of each
    # path. j is the certification position of the larger mask.
    def payments(k,t,s,r):
        d = s-t
        D = a(k)-t+1
        for e in range(a(k+1)+1):
            for j in range(1,n-d+1):
                late = max(0,d-max(0,e-j))
                older = max(0,r+1-j)
                if j > e:
                    assert late > D
                else:
                    assert k+2 < n
                    assert n-r >= a(k+2)
                    assert late+older >= D+a(k+1)-e+2

    total = 0
    for k in range(2,n-1):
        h = n-k
        m,M = sorted((k,h))
        T = (h-1)*n+1
        for i in range(1,n+1):
            assert dist[interval(k,i)] == T+i-1
        for r in range(1,k):
            assert dist[hole(k,0,r)] >= T
        targets = {}
        for t in range(1,m):
            u = (n-1-t)//m*m
            ends = [t+u,t+M]
            group = list(range(n))
            def join(i,j):
                a,b = group[i],group[j]
                group[:] = [a if x==b else x for x in group]
            for i in range(t+1,n):
                join(i,(i+k)%n)
            if group[t] == group[t+k]:
                continue
            for s in ends:
                assert s >= M and s-t >= m
                join(s,n-1)
                r = n-1-s
                if not r:
                    continue
                x = hole(k,s,r)
                targets.setdefault(t,[]).append(x)
                payments(k,t,s,r)
                total += 1
                for i in range(s,0,-1):
                    g,f = pull(hole(k,i,r))
                    assert g == hole(k,i-1,r)
                    if i==1:
                        assert f == hole(k+1,0,r+1)
                    elif f != hole(k,i,r):
                        assert dist[f] > T+t-1
                y = hole(k+1,0,r+1)
                for l in range(r+1):
                    assert dist[y] >= T-n-l
                    g,f = pull(y)
                    if l<r:
                        assert f==y
                    y = g
            assert group[t] == group[t+k]
        if targets:
            for e in range(a(k+1)+1):
                path_cost(k,e,T,targets)
    print(n,total,n*n//4-n+1,flush=True)


if __name__ == '__main__':
    for n in range(3,14):
        check(n)
