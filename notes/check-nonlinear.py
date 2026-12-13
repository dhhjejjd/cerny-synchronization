"""Integer set operations and elimination over GF(2). Python 3.10+."""
from math import gcd

def rank(rows):
    piv={}
    for x in rows:
        while x:
            i=x.bit_length()-1
            if i not in piv:
                piv[i]=x
                break
            x^=piv[i]
    return len(piv)

def rotate(x,n):
    return (x>>1)|((x&1)<<(n-1))

def feature(x,n,k):
    m=min(k,n-k)
    out=0
    for t in range(1,n):
        if t<m:
            bit=(1-(x>>(t-1)&1))*(x>>t&1)
        elif k<=n-k:
            bit=x>>t&1
        else:
            bit=1-(x>>(t-m)&1)
        out|=bit<<(t-1)
    return out|(1<<(n-1))

def test(n):
    full=(1<<n)-1
    # Bit zero denotes physical state n-1, then states 0,...,n-2.
    g=[rotate(x,n) for x in range(full+1)]
    f=[(x&~1)|((x>>1)&1) for x in range(full+1)]
    levels=[[] for _ in range(n)]
    for s in range(1,full):
        levels[s.bit_count()].append(s)
    # Independent shortest inverse search from all singletons.
    frontier=set(levels[1])
    seen=set(frontier)
    dist=0
    while full not in seen:
        assert frontier
        frontier={p[s] for p in (f,g) for s in frontier}-seen
        seen.update(frontier)
        dist+=1
    assert dist==(n-1)**2
    done={full}
    total=0
    for k in range(n-1,1,-1):
        m=min(k,n-k)
        total+=m-1
        live=set(levels[k])
        phi={x:feature(x,n,k) for x in live}
        # Rank of all affine rows restricted to cyclic intervals.
        intervals=[]
        s=(1<<k)-1
        for _ in range(n):
            intervals.append(s)
            s=g[s]
        assert rank(x|(1<<n) for x in intervals)==n-gcd(n,k)+1
        assert rank(phi[x] for x in intervals)==n
        # Codimension modulo affine functions via stacked evaluations.
        assert rank((phi[x]<<(n+1))|x|(1<<n) for x in live)==n+m-1
        for t in range(1,n+1):
            ready={x for x in live if f[x] in done or g[x] in done}
            if t<m:
                avoid={x for x in levels[k] if not ((x>>1)&~x&((1<<t)-1))}
                assert rank(x|(1<<n) for x in avoid)==n
                assert avoid<=live-ready
            add={x for x in live if phi[x]>>(t-1)&1}
            assert add and add<=ready
            assert len(add.intersection(intervals))==1
            done.update(add)
            live-=add
        assert not live
    assert total==n*n//4-n+1
    print(n,dist,total)

if __name__=='__main__':
    for n in range(3,16):test(n)
