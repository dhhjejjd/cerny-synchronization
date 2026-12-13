"""Exact rational affine-round search for the classical family. Python 3.10+."""
from functools import lru_cache
from math import gcd
def solve(n):
    F=(1<<n)-1
    layers=[[x for x in range(1,F) if x.bit_count()==k] for k in range(2,n)]
    intervals=[(((1<<k)-1)<<i&F)|(((1<<k)-1)>>(n-i)) for k in range(n-1,1,-1) for i in range(1,n+1)]
    pull=[(x>>1|((x&1)<<(n-1)),(x&~1)|((x>>1)&1)) for x in range(F)]
    # At fixed positive size the constant is in the span of the bits.
    @lru_cache(50000)
    def linear(k,unready):
        basis={}
        def reduce(x):
            row=[x>>i&1 for i in range(n)]
            for j,y in sorted(basis.items()):
                if row[j]:
                    row=[z*y[j]-row[j]*w for z,w in zip(row,y)]
                    h=gcd(*row)
                    if h>1:row=[v//h for v in row]
            return row
        for x in unready:
            r=reduce(x)
            if any(r):
                basis[next(i for i,z in enumerate(r) if z)]=r
                if len(basis)==n:return frozenset()
        return frozenset(x for x in layers[k] if any(reduce(x)))
    states={frozenset([F]):()}
    # At the tight deadline even an unrestricted schedule must
    # certify these intervals in this order, one in each round.
    for i,target in enumerate(intervals):
        todo={}
        for done,paid in states.items():
            basic=set(done)
            adv=set(done)
            for k,L in enumerate(layers):
                un=[]
                for x in L:
                    if x in done: continue
                    g,f=pull[x]
                    if g in done or f in done:adv.add(x)
                    else:un.append(x)
                if not un:basic.update(L)
                elif len(un)<len(L):basic.update(linear(k,tuple(un)))
            for new,path in [(basic,paid),(adv,paid+(i+1,))]:
                if target not in new: continue
                X=frozenset(new)
                if X not in todo or len(todo[X])>len(path):todo[X]=path
        # Discard a state if a superset costs no more.
        states={}
        for X in sorted(todo,key=lambda a:(len(todo[a]),-len(a))):
            if not any(X<=Y for Y in states):states[X]=todo[X]
    p=min(states.values(),key=len)
    return len(p)

def lower_checks(n):
    for k in range(2,n):
        m=min(k,n-k)
        # Rows are bit vectors augmented by a constant, in GF(2).
        I=(1<<k)-1
        full=(1<<n)-1
        intervals=[(I<<i&full)|(I>>(n-i)) for i in range(1,n+1)]
        def rank(rows):
            piv={}
            for x in rows:
                x|=1<<n
                while x:
                    j=x.bit_length()-1
                    if j not in piv:
                        piv[j]=x
                        break
                    x^=piv[j]
            return len(piv)
        if 2*k==n:
            assert rank(intervals)==m+1
        else:
            flat=[x for x in range(1,full) if x.bit_count()==k
                  and (x&((1<<m)-1)) in (0,(1<<m)-1)]
            assert rank(flat+intervals[m-1:])==n
        # Both inverse letters preserve intervals. A path from
        # size n to size 1 must visit all starts at this size.
        for i,x in enumerate(intervals,1):
            g=(x>>1)|((x&1)<<(n-1))
            f=(x&~1)|((x>>1)&1)
            assert g==intervals[i-2]
            assert f.bit_count()==k+(i==1)-(i==n-k+1)

if __name__=='__main__':
    import sys
    limit=int(sys.argv[1]) if len(sys.argv)>1 else 12
    for n in range(3,16):lower_checks(n)
    for n in range(3,limit+1):
        result=solve(n)
        print(n,result,n*n//4-n+1,flush=True)
        if n<=13:assert result==n*n//4-n+1
