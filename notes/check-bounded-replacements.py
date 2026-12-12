"""Exact bounded-replacement tests. Python 3 standard library."""
from collections import deque
from functools import lru_cache
from pathlib import Path
import runpy
db=runpy.run_path(str(Path(__file__).with_name("check-shortest-cuts.py")))["debruijn"]

def example(k,r):
    assert k>=2 and r>=1
    R=r+1
    C,T,Z=2*k,2*k+R,2*k+2*R
    n=2*k+3*R
    letters=[]
    for op in 'AcRFDJ':
        def move(x):
            if x>=Z:
                return (x+1 if x<n-1 else 0) if op=='J' else Z
            if op=='J': return x
            if x>=T:
                if op=='A': return x+1 if x<T+r else C
                return T
            if x>=C:
                if op=='A':return C
                if op=='c':return x+1 if x<C+r else T
                if x<C+r:return T
                return Z if op=='D' else C
            if op=='A':return x-x%2+int(x//2==k-1)
            if op=='c':return x
            if op=='D':return Z if x%2==int(x//2==0) else T
            return 2*((x//2-1)%k)+(x%2 ^ int(op=='F' and x<2))
        letters.append(tuple(map(move,range(n))))
    m=2**(k-1)
    bits=db(k-1)
    stream=bits+bits[:k-1]
    assert stream[:k]==[0]*(k-1)+[1] and stream[m-1:]==[1]+[0]*(k-1)
    ops=[2+(stream[i]^stream[i+k]) for i in range(m-1)]+[4]
    w=[0]*R
    for op in ops:w.extend([1]*r+[op])
    return letters,w

def apply(S,f):
    return frozenset(f[x] for x in S)

def distances(fs,S,depth):
    seen={S}
    todo=deque([(S,0)])
    while todo:
        u,k=todo.popleft()
        yield u,k
        if k<depth:
            for f in fs:
                v=apply(u,f)
                if v not in seen:
                    seen.add(v)
                    todo.append((v,k+1))

def verify(k,r,exhaust=True):
    fs,w=example(k,r)
    n=len(fs[0]);Q=frozenset(range(n));R=r+1
    assert len(w)==R*(1+2**(k-1))
    for reverse in (False,True):
        seen={0}
        while True:
            past=len(seen)
            if reverse:seen.update([x for x in Q if any(f[x] in seen for f in fs)])
            else:seen.update([f[x] for x in seen for f in fs])
            if len(seen)==past:break
        assert seen==Q
    short=Q
    for a in [4]+[5]*R+[4]:short=apply(short,fs[a])
    assert len(short)==1
    # Jump from just after initialization to the command of the
    # complementary window. The unready clock and every data state fail.
    b=db(k-1)
    cycle=b+b[:k-1]
    u=next(i for i in range(len(b)) if cycle[i:i+k]==[1]*(k-1)+[0])
    j=R*(1+u)+r
    assert j-R>R
    edited=Q
    for a in w[:R]+[5]*R+w[j:]:edited=apply(edited,fs[a])
    assert edited=={2*k+R}
    # Bit j marks a suffix at cut j identifying x and y.
    same=[[0]*n for _ in Q]
    suffix=tuple(range(n))
    for j in range(len(w),0,-1):
        bit=1<<j
        blocks={}
        for x,y in enumerate(suffix):blocks.setdefault(y,[]).append(x)
        for block in blocks.values():
            for x in block:
                for y in block:same[x][y]|=bit
        suffix=tuple(suffix[x] for x in fs[w[j-1]])
    @lru_cache(None)
    def latest(U):
        x=next(iter(U))
        ans=same[x][x]
        for y in U:ans &= same[x][y]
        return ans.bit_length()-1
    # At layer d keep the smallest prefix index for each image.
    # An earlier or equal prefix seen at a previous layer dominates:
    # every continuation also fits its remaining budget.
    S=Q
    layer={}
    for i,a in enumerate(w):
        layer.setdefault(S,i)
        S=apply(S,fs[a])
    assert len(S)==1
    best={}
    for d in range(r+1):
        following={}
        for U,i in layer.items():
            if best.get(U,len(w))<=i:continue
            best[U]=i
            if latest(U)>i+d:
                raise AssertionError((k,r,i,latest(U),d))
            if d==r:continue
            for f in fs:
                V=apply(U,f)
                if i<following.get(V,len(w)) and i<best.get(V,len(w)):
                    following[V]=i
        layer=following
    rt=next(d for U,d in distances(fs,Q,2*r+3) if len(U)==1) if exhaust else None
    assert not exhaust or rt==r+3
    print(k,r,'n',n,'length',len(w),'intervals',len(w)*(len(w)+1)//2,'checked images',latest.cache_info().currsize,'threshold',rt,'min replacement',R,flush=True)
if __name__=='__main__':
    for k,r in [(2,1),(3,2),(4,3),(5,5),(6,6),(8,8),(9,9),(9,20)]:
        verify(k,r)
