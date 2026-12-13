"""Checks for the two-prime-cycle weighted bound. Python 3.10+."""
from itertools import product
from random import Random


def data(p,f):
    a=list(range(1,p))+[0]+list(range(p+1,2*p))+[p]
    h=[-1]*p+[-2]*p
    pre=[[] for _ in a]
    for i,j in enumerate(f):
        pre[j].append(i)
        h[j]+=1+(i>=p)
    return a,h,pre


def sync(p,f):
    a,_,pre=data(p,f)
    q=[(i,i) for i in range(2*p)]
    seen=set(q)
    for i,j in q:
        for x,y in [(a.index(i),a.index(j))]+list(product(pre[i],pre[j])):
            e=tuple(sorted((x,y)))
            if e not in seen:
                seen.add(e)
                q.append(e)
    return len(q)==p*(2*p+1)


def masks(p,f):
    a,h,_=data(p,f)
    assert sum(h[:p])==sum(h[p:])==0
    if not any(h[:p]) or not any(h[p:]):
        return False
    U=set()
    for x in product((0,1),repeat=2*p):
        if not 0<sum(x)<2*p:
            continue
        if all(sum(h[i]*x[i//p*p+(i+j)%p] for i in range(2*p))==0
               for j in range(p)):
            U.add(x)
    assert len({sum(x)+sum(x[p:]) for x in U})<=p+1
    if not sync(p,f):
        return False
    # At level j the new tests require the rotated pullback under f
    # to remain neutral for all shifts through j-1.
    V=U.copy()
    for j in range(1,p+1):
        V={x for x in V if tuple(x[i//p*p+(i+j-1)%p] for i in f) in U}
        assert len(V)<=2**(p+1-j)-2 if j<p else len(V)<=2
    assert all(sum(x[:p]) in (0,p) and sum(x[p:]) in (0,p) for x in V)
    assert all(tuple(x[i] for i in f) not in V for x in V)
    return True


def example(p,H):
    m=2*p
    f=list(range(m))
    f[0],f[1],f[p]=p,p+2,0
    assert sync(p,f)
    a,h,pre=data(p,f)
    assert h[:2]==[1,-1] and h[p:p+3]==[-1,0,1]
    a += [0 if j==0 else m+j-1 for j in range(H)]
    b=[i//p*p+(i-H)%p for i in f]+[0]*H
    if H:
        b[p]=m+H-1
    def mass(S):
        return len(S)+sum(x>=p for x in S)
    def back(S):
        return {i for j in S for i in pre[j]}
    def rotate(S):
        return {i//p*p+(i-1)%p for i in S}
    S={p+2}
    pieces=[]
    while len(S)<m:
        for j in range(p+1):
            T=S
            for _ in range(max(0,j-1)):
                T=rotate(T)
            if j:
                T=back(T)
            for k in range(p):
                U=back(T)
                if mass(U)>mass(S):
                    break
                T=rotate(T)
            else:
                continue
            break
        else:
            raise AssertionError('no gain')
        pieces.append('b'+'a'*(H+k)+('b'+'a'*(H+j-1) if j else ''))
        S=U
    w='a'*H+''.join(reversed(pieces))
    S=set(range(m+H))
    for c in w:
        g=a if c=='a' else b
        S={g[i] for i in S}
    assert S=={p+2}
    bound=H+(3*p-2)*(p+H)-(p-1)+(p+1)*(p+H)-(3*p-19)+2*(H+1)
    assert (m+H-1)**2-bound==(H-2)**2+p-25
    assert len(w)<=bound<(m+H-1)**2
    print(p,H,len(w),bound)


if __name__=='__main__':
    rng=Random(41)
    p=5
    total=0
    for _ in range(120):
        r=rng.randint(1,2)
        f=[rng.randrange(p,2*p) for _ in range(2*r)]
        f+=[rng.randrange(p) for _ in range(p-2*r)]
        f+=[rng.randrange(p) for _ in range(r)]
        f+=[rng.randrange(p,2*p) for _ in range(p-r)]
        f=rng.sample(f[:p],p)+rng.sample(f[p:],p)
        total+=masks(p,f)
    print('Small synchronized cases:',total)
    for p in (29,31,37,41):
        for H in (0,2,p):
            example(p,H)
