"""Python 3.10+, assertions enabled. Checks for top-height.md."""
from pathlib import Path
from itertools import combinations,product
from math import comb
from functools import cache
import runpy

old = runpy.run_path(str(Path(__file__).with_name("check-layer-obstruction.py")))
lib = old["lib"]
rank = lib["rank"]


@cache
def partitions(n,k):
    if n==k:
        return 1
    if not k or n<k:
        return 0
    return k*partitions(n-1,k)+partitions(n-1,k-1)


def bound(h,d):
    n = h+d+1
    return min(partitions(n,h),sum(comb(n,j) for j in range(1,d+3)))


def check(n,F,w,scope=None,all_sets=True):
    P,T = lib["cuts"](n,F,w)
    if scope is None:
        scope = range(1,len(w))
    data = []
    for i in scope:
        S = sorted(set(P[i]))
        W = [sum(1<<j for j in range(n) if t[j]==a)
             for t in (T[i],T[i+1]) for a in set(t)-{t[0]}]
        r,t = rank(W),len(set(T[i]))
        assert r>=t>=2
        E = [(S[0],y) for y in S[1:]]
        M = [(f<<(n*x))^(f<<(n*y)) for x,y in E for f in W]
        data.append((r,t,S,W,M))
    for (r,t,S,W,_),(s,u,A,B,_) in combinations(data,2):
        if r==t==s==u and rank(W+B)==r:
            assert not set(A)<=set(S) and not set(S)<=set(A)
            for x,y in combinations(set(S)&set(A),2):
                assert all(((f>>x)^(f>>y))&1==0 for f in W)

    def verify(I):
        h = max(r for r,t,S,W,M in I)
        top = [(S,W) for r,t,S,W,M in I if r==t==h]
        a = old["layers"]["score"](n,[(S,1) for r,t,S,W,M in I if r==h])
        F0 = old["layers"]["score"](n,[(S,r) for r,t,S,W,M in I])
        R = rank(v for r,t,S,W,M in I for v in M)
        d = R-F0
        assert d>=0
        q = min(a,d)
        assert 2*len(top)<=(h+1)*(a-q)+2*q*bound(h,d)
        if h==3:
            b = (F0-3*a)//2
            low = sum(r==2 for r,t,S,W,M in I)
            assert len(I)-low-len(top)<=1
            if len(I)>R and d==0:
                assert low>=a+2*b
            if low==0 and len(I)>R and d==1:
                assert a<=22 and len(I)<=68
        return d

    if not data:
        return 0,0
    if not all_sets:
        return 1,int(verify(data)>0)
    total = positive = 0
    for k in range(1,len(data)+1):
        for I in combinations(data,k):
            total += 1
            positive += int(verify(I)>0)
    return total,positive


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert bound(3,1)==25
    for n in (2,3,4):
        words = total = positive = 0
        for F in combinations(product(range(n),repeat=n),2):
            for w in lib["shortest"](n,F):
                a,b = check(n,F,w)
                words += 1
                total += a
                positive += b
        print(n,words,total,positive,flush=True)
    for F,c in (old["timer"](),old["binary"](6),old["binary"](7)):
        n = len(next(iter(F.values())))
        I = [len("".join(c[:i])) for i in range(1,10)]
        print(n,check(n,F,"".join(c),I))
    for n in range(3,15):
        F = (tuple(range(1,n))+(0,),tuple(range(n-1))+(0,))
        w = (1,)+((0,)*(n-1)+(1,))*(n-2)
        check(n,F,w,all_sets=False)
