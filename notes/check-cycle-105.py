"""Finite certificate for cycle-105.md. Python 3 and NumPy; no floating point.
Run with assertions enabled. All enumeration bounds are inclusive.
"""
from itertools import product
from math import gcd
from collections import Counter
import numpy as np

if not __debug__:
    raise RuntimeError("run without -O")

SEEDS = np.array(list(product(range(-2,3),repeat=6)),dtype=np.int64)

def weights(a,b,c,L):
    w=[1]
    for size,step in [(c,a),(b,c),(L,b),(a,L)]:
        out=[0]*(len(w)+(size-1)*step)
        for i,x in enumerate(w):
            for j in range(size):
                out[i+j*step]+=x
        w=out
        if size==L:
            assert [i for i,x in enumerate(w) if not x]==[1,2,4,len(w)-5,len(w)-3,len(w)-2]
    return w

def impulse(j,w,a,b,c,L):
    # Initial coefficients 0..M-1 have one unit at j.
    # Multiply by W and truncate below degree M; then divide by W.
    M=len(w)-1
    N=105*L
    f=[0]*j+w[:M-j]+[0]*(N-M)
    for size,step in [(c,a),(b,c),(L,b),(a,L)]:
        for i in range(N-1,step-1,-1):
            f[i]-=f[i-step]
        h=size*step
        for i in range(h,N):
            f[i]+=f[i-h]
    assert f[:M]==[int(i==j) for i in range(M)]
    assert f[M]==0
    return f

def rank_five(f,L):
    # CRT rows: x modulo L, y modulo 105. Center by subtracting row zero.
    # A nonzero 5-minor mod 101 certifies rational rank at least five.
    b=105
    mat=f[(np.arange(L)[:,None]*b+np.arange(b)*L)%(L*b)]
    mat=(mat-mat[:1])%101
    r=0
    for col in range(b):
        nz=np.flatnonzero(mat[r:,col])
        if len(nz)==0: continue
        j=nz[0]+r
        mat[[r,j]]=mat[[j,r]]
        mat[r+1:]=(mat[r+1:]*mat[r,col]-mat[r+1:,col,None]*mat[r])%101
        r+=1
        if r==5: return True
    return False

def certificate(a,b,c,L,verify=False):
    w=weights(a,b,c,L)
    M=len(w)-1
    assert M==(a+b-1)*L+c*(a+b)-15
    gaps=[1,2,4,M-4,M-2,M-1]
    assert [i for i,x in enumerate(w) if not x]==gaps
    basis=[impulse(j,w,a,b,c,L) for j in gaps]
    assert max(max(map(abs,v)) for v in basis)<2**30
    e=np.array(basis,dtype=np.int64).T
    # With six coefficients of size <=2 all signed int64 products are safe.
    if verify:
        # Independent direct check of the entire cyclic recurrence.
        assert sum(w)*2**30 < 2**62
        accum=np.zeros_like(e)
        for i,v in enumerate(w):
            if v: accum+=v*np.roll(e,-i,axis=0)
        assert not accum.any()
    candidates=SEEDS
    for j in np.argsort(-abs(e).sum(1)):
        candidates=candidates[abs(candidates@e[j])<=2]
        if len(candidates)==1: break
    assert any(not v.any() for v in candidates)
    for v in candidates:
        if v.any():
            assert rank_five(e@v,L),(a,b,c,L,v)
    return len(candidates)-1, e

def rows(e,L):
    # Compare actual CRT rows as tuples of six basis coefficients.
    cols=(np.arange(105)-0)*L*pow(L,-1,105)
    ix=(np.arange(L)[:,None]*105*pow(105,-1,L)+cols)%(L*105)
    return {row.tobytes() for row in e[ix]}

if __name__=='__main__':
    stats=Counter()
    for a,b,c in [(3,7,5),(7,5,3),(3,5,7)]:
        for L in range(11,256):
            if gcd(L,105)!=1 or (L<151 and L%2==0): continue
            cnt,e=certificate(a,b,c,L,L in (11,13,151,211))
            stats['instances']+=1
            stats['seeds']+=len(SEEDS)
            stats['nonzero bounded']+=cnt
            if L==11: print((a,b,c,L),cnt)
            if L in (151,152,157,167,211):
                _,larger=certificate(a,b,c,L+105)
                assert rows(e,L)==rows(larger,L+105)
                stats['row comparisons']+=1
    print(stats)

