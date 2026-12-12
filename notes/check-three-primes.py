"""Exact finite checks. Python 3 standard library, no floating point."""
from itertools import product,combinations,combinations_with_replacement
from math import gcd,prod
from collections import Counter

primes=(3,5,7)
def graph_test(shape):
    nodes={(i,j) for i,t in enumerate(shape) for j in range(1,t+1)}
    pairs=list(combinations(range(3),2))
    # Cross edges form a down-set in the two exponent coordinates.
    options=[]
    for i,j in pairs:
        options.append([{((i,x),(j,y)) for x,h in enumerate(seq,1)
                         for y in range(1,h+1)}
                        for heights in combinations_with_replacement(range(shape[j]+1),shape[i])
                        for seq in [heights[::-1]]])
    count=steps=0
    for selections in product(*options):
        edges=set().union(*selections)
        def edge(x,y):
            return x[0]==y[0] or tuple(sorted((x,y))) in edges
        def clique(S):
            return all(edge(x,y) for x,y in combinations(S,2))
        def top(S,i):
            return max((x[1] for x in S if x[0]==i),default=0)
        S=nodes.copy()
        factors=[]
        while S:
            choices=[]
            for i in range(3):
                h=top(S,i)
                if h:
                    v=(i,h)
                    C={u for u in S if edge(u,v)}
                    choices.append((i,C,clique(C)))
            assert sum(not x[2] for x in choices)<=1
            i,C,_=next(x for x in choices if x[2])
            t=prod(p**top(C,j) for j,p in enumerate(primes))
            factors.append((t,primes[i]))
            S.remove((i,top(S,i)))
            steps+=1
        w=[1]
        for t,p in reversed(factors):
            step=t//p
            v=[0]*(len(w)+t-step)
            for j,c in enumerate(w):
                for i in range(p): v[j+step*i]+=c
            w=v
            assert min(w)>0
        d=0
        for powers in product(*(range(t+1) for t in shape)):
            if not clique([(i,e) for i,e in enumerate(powers) if e]): continue
            t=prod(p**e for p,e in zip(primes,powers))
            d+=prod((p-1)*p**(e-1) for p,e in zip(primes,powers) if e)
            assert len({sum(w[j::t]) for j in range(t)})==1
        assert len(w)==d
        count+=1
    return count,steps

def example():
    n,m,l=11025,315,3675
    f=[{m:0,l:m+l,1:2,2:1}.get(x,x) for x in range(n)]
    assert gcd(m,l)==105 and m*l//105==n
    assert len(set(f))==n-2 and all(f[1]%t!=f[1+t]%t for t in (m,l))
    S=[int(x%m==0 or x%l==1) for x in range(n)]
    # Verify a short explicit expansion without enumerating the power set.
    for i in range(-4,5):
        for j in range(-4,5):
            size=sum(S[(f[(y+i)%n]+j)%n] for y in f)
            if size>sum(S):
                print('rotations',i,j,'length',2+2*abs(i)+2*abs(j),'sizes',sum(S),size)
                return
    raise AssertionError('no expansion')

def rows():
    tested=0
    for p,q,r in [(3,5,7),(5,3,7),(7,3,5)]:
        P,Q,R=p*p,q*q,r*r
        n=P*Q*R
        for i,j,k,h in product(range(2),range(2),range(3),range(3)):
            if max(k,h)!=2: continue
            m,l=P*q**j*r**k,p**i*Q*r**h
            if m+l>=n: continue
            f=[{m:0,l:m+l}.get(x,x) for x in range(n)]
            for u,v in product(range(j+1),range(k+1)):
                t=P*q**u*r**v
                C=[int(y%Q==0) for y in f]
                hist=Counter(sum(C[x::t]) for x in range(t))
                H=R//r**v
                assert hist[H+1]==1 and H+1<n//t
                tested+=1
    return tested

if __name__=='__main__':
    out=[graph_test(s) for s in product(range(3),repeat=3)]
    print('graphs and deletion steps',tuple(map(sum,zip(*out))))
    print('shape (2,2,2)',out[-1])
    print('histograms',rows())
    example()

    # Four chains: obstruction to the graph lemma only.
    orders=(21,33,35,55)
    assert all(231%t==0 or 385%t==0 for t in orders)
    for x in (3,5,7,11):
        y,z=[t//x for t in orders if t%x==0]
        assert y*z not in orders
