"""Python 3.10+. Exact checks for small-grid.md."""
from itertools import product
from math import gcd

def fold(v,d):
    return [sum(v[j::d]) for j in range(d)]

def orders(v):
    energy={}
    n=len(v)
    for d in range(1,n+1):
        if n%d==0:
            energy[d]=d*sum(x*x for x in fold(v,d))-sum(a for r,a in energy.items() if d%r==0)
            assert energy[d]>=0
    return {d for d,a in energy.items() if a}

def push(v,f):
    u=[0]*len(v)
    for x,y in enumerate(f):u[y]+=v[x]
    return u

def example(p,q):
    P,Q=p*p,q*q
    n=P*Q
    c=next(i for i in range(n) if i%P==p and i%Q==q)
    x=[int(i%P==0)-int(i%P==p) for i in range(n)]
    y=[int(i%Q==0)-int(i%Q==q) for i in range(n)]
    h=[a+b+a*b for a,b in zip(x,y)]
    assert min(h)==-1 and max(h)==3 and sum(h)==0
    assert orders(h)=={P,Q,n}
    assert any(fold(h,n//p)) and any(fold(h,n//q))
    f=[i for i,w in enumerate(h) for _ in range(w+1)]
    if not any(fold(push(h,f),p*q)):
        j=next(i for i,v in enumerate(f) if v%(p*q)==1)
        f[0],f[j]=f[j],f[0]
    assert any(fold(push(h,f),p*q))
    A=[(c+3-i)%n for i in range(n)]
    B=[(c+4-i)%n for i in range(n)]
    tau=list(range(n))
    tau[1],tau[2]=2,1
    assert push(h,tau)==h
    v=push(h,A)
    for _ in range(3):
        v=push(push(v,B),A)
    assert v==[a*b-a-b for a,b in zip(x,y)]
    assert orders([i-j for i,j in zip(h,v)])=={P,Q}
    assert orders([i+j for i,j in zip(h,v)])=={n}
    # Four independent rows modulo 101 after projection off the top.
    rows=[fold(w,P)+fold(w,Q) for w in (h,push(h,A),push(h,B),push(h,f))]
    basis={}
    for row in rows:
        for j,z in enumerate(row):
            if not z%101:continue
            if j not in basis:
                basis[j]=row
                break
            b=basis[j]
            row=[(a*b[j]-z*t)%101 for a,t in zip(row,b)]
    assert len(basis)==4
    L=P-p+Q-q
    K=(P-p)*(Q-q)
    assert L+7<=K and 2*(n-K)<n
    print(n,L,K,len(basis))

def dimensions():
    # Minimal forbidden orders on at most three prime chains of height two.
    primes=(3,5,7)
    vertices=list(product(range(3),repeat=3))
    choices=[v for v in vertices if 1<=sum(bool(x) for x in v)<=2]
    def le(v,w):return all(a<=b for a,b in zip(v,w))
    def phi(v):
        z=1
        for p,i in zip(primes,v):
            if i:z*=p**(i-1)*(p-1)
        return z
    n=(3*5*7)**2
    count=0
    def visit(stack,left):
        nonlocal count
        if stack:
            K=sum(phi(v) for v in vertices if any(le(s,v) for s in stack))
            assert 2*K>n
            count+=1
        for i,v in enumerate(left):
            visit(stack+[v],[w for w in left[i+1:] if not le(v,w) and not le(w,v)])
    visit([],choices)
    print('antichains',count)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    dimensions()
    for p,q in [(3,5),(3,7),(5,7),(3,11),(5,11),(7,11),(11,13)]:
        example(p,q)
