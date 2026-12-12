from itertools import combinations
from math import gcd,lcm
from functools import cache
from collections import Counter,deque

@cache
def divs(n):
    return [i for i in range(1,n+1) if n%i==0]

@cache
def phi(n):
    return sum(gcd(i,n)==1 for i in range(n))

@cache
def ram(r,k):
    # Sum of exp(2 pi i j k/r) over primitive j, via all r-th roots.
    return (r if k%r==0 else 0)-sum(ram(t,k%t) for t in divs(r) if t<r)

def zero_orders(n,b,c,d):
    # Positive locations 0,b; missing outputs c,d.
    m=gcd(n,c,b-d)
    l=gcd(n,d,b-c)
    return [r for r in divs(n) if m%r==0 or l%r==0 or
            (r%2==0 and b%r==(c-d)%r==r//2)]

def independent(n,b,c,d):
    v=[(0,1),(b,1),(c,-1),(d,-1)]
    # Sum of squared magnitudes over primitive frequencies.
    return [r for r in divs(n) if
            sum(s*t*ram(r,(x-y)%r) for x,s in v for y,t in v)==0]

def cover(Z):
    blocks=[]
    for r in Z:
        if r==1: continue
        keep=[]
        for t in blocks:
            if gcd(r,t)>1: r=lcm(r,t)
            else: keep.append(t)
        blocks=keep+[r]
    return blocks

def classify(n,b,c,d):
    z=zero_orders(n,b,c,d)
    assert z==independent(n,b,c,d)
    D=sum(map(phi,z))
    periods=cover(z)
    if z==divs(max(z)): return 'single'
    if max(periods)<=D: return 'cover'
    return 'outside'

def automaton(n,b,c,d):
    Q=range(n)
    maps=[[(-x)%n for x in Q],[(1-x)%n for x in Q],
          [{c:0,d:b}.get(x,x) for x in Q], [{0:1,1:0}.get(x,x) for x in Q]]
    assert classify(n,b,c,d)=='cover'
    z=zero_orders(n,b,c,d)
    D=sum(map(phi,z))
    blocks=cover(z)
    inv=[]
    for f in maps:
        bits=[0]*n
        for x,y in enumerate(f): bits[y]|=1<<x
        tab=[0]
        for bit in bits: tab += [z|bit for z in tab]
        inv.append(tab)
    full=(1<<n)-1
    def distance(starts,goal):
        seen=set(starts)
        queue=deque((s,0) for s in starts)
        while queue:
            u,k=queue.popleft()
            if u.bit_count()>goal: return k
            for tab in inv:
                v=tab[u]
                if v not in seen:
                    seen.add(v)
                    queue.append((v,k+1))
        raise AssertionError('unreachable')
    rt=distance([1<<i for i in Q],n-1)
    assert rt<=(n-1)**2
    worst=0
    for s in range(1,full):
        a=[(s>>i)&1 for i in Q]
        k=distance([s],s.bit_count())
        worst=max(worst,k)
        assert k<=n
        if all(a[i]+a[(i+b)%n]==a[(i+c)%n]+a[(i+d)%n] for i in Q):
            ms=[m for m in blocks if a==a[m:]+a[:m]]
            assert len(ms)==1
            m=ms[0]
            assert k<=max(n-D+m,2*m-2)
    print(n,z,'reset',rt,'worst expansion',worst,'targets',full-1)

if __name__=='__main__':
    counts=Counter()
    outside=None
    for n in range(4,37):
        for b in range(1,n):
            for c,d in combinations([i for i in range(1,n) if i!=b],2):
                kind=classify(n,b,c,d)
                counts[kind]+=1
                if kind=='outside' and outside is None: outside=(n,b,c,d)
                if n%2 and gcd(n,b,c,d)==1: assert kind!='outside'
    print(counts, 'first outside',outside)
    for n,b,c,d in [(12,2,3,5),(12,7,3,4),(15,8,3,5),(18,11,2,9)]:
        automaton(n,b,c,d)

    # A mixed binary column at degree 45, outside the theorem.
    assert classify(45,24,9,15)=='outside'
    a=[int(i%9==0 or i%15==1) for i in range(45)]
    assert sum(a)==8 and all(a!=a[j:]+a[:j] for j in range(1,45))
    assert all(a[i]+a[(i+24)%45]==a[(i+9)%45]+a[(i+15)%45] for i in range(45))
    print('Mixed-period obstruction verified')
