"""Direct checks for two equal cycles and a transient chain. Python 3.10+."""
from collections import Counter
from itertools import product


def example(p,H):
    m=2*p
    a=[i//p*p+(i+1)%p for i in range(m)]
    a += [0 if j==0 else m+j-1 for j in range(H)]
    f=[0]+list(range(p+1,2*p))+[p]+list(range(1,p))
    f[p+2],f[p+3]=0,1
    b=[i//p*p+(i-H)%p for i in f]+[0]*H
    if H:
        b[0]=m+H-1
    return a,b,f


def image(S,f):
    return {f[x] for x in S}


def power(a,H):
    f=list(range(len(a)))
    for _ in range(H):
        f=[a[x] for x in f]
    return f


def push(f,v):
    y=[0]*len(v)
    for i,x in enumerate(v):
        y[f[i]]+=x
    return y


def basis(rows):
    # A nonzero minor mod 1009 also certifies rational independence.
    piv={}
    for r in rows:
        x=r[:]
        for j,y in sorted(piv.items()):
            x=[(s-x[j]*t)%1009 for s,t in zip(x,y)]
        j=next((i for i,t in enumerate(x) if t%1009),None)
        if j is not None:
            piv[j]=[t*pow(x[j],-1,1009)%1009 for t in x]
    return list(piv.values())


def check(p,H,replay):
    a,b,f=example(p,H)
    m=2*p
    C=set(range(m))
    P=power(a,H)
    assert set(P)==C and [P[b[i]] for i in range(m)]==f
    pi=a[:m]
    h=[f.count(i)-1 for i in range(m)]
    assert h==[1,1,-1,-1]+[0]*(m-4)
    rows=[]
    for _ in range(p):
        rows.append(h)
        h=push(pi,h)
    assert all(sum(col)==0 for col in zip(*rows))
    V=basis(rows)
    assert len(V)==p-1
    for expected in (m-2,m-1):
        V=basis(V+[push(g,x) for g in (pi,f) for x in V])
        assert len(V)==expected
    L=H+1
    bound=H+L+(m-2)*(2*L+p-1)+1
    assert bound<(m+H-1)**2
    if not replay:
        return
    # Work from a singleton, expanding by actual return words.
    S={0}
    suffix=[]
    counts=Counter()
    def pre(S,g):
        return {i for i,x in enumerate(g) if x in S}
    for step in range(m-1):
        if S==C:
            break
        for extra in ('','a','f','fa'):
            T=S
            for c in reversed(extra):
                T=pre(T,pi if c=='a' else f)
            for j in range(p):
                U=pre(T,f)
                if len(U)>len(S):
                    break
                T=pre(T,pi)
            else:
                continue
            break
        else:
            raise AssertionError('no growth')
        if not step:
            assert not extra and not j
        counts[extra]+=1
        S=U
        suffix.append('b'+'a'*(H+j)+extra.replace('f','b'+'a'*H))
    w='a'*H+''.join(reversed(suffix))
    assert counts['fa']<=1
    Q=set(range(m+H))
    for letter in w:
        Q=image(Q,a if letter=='a' else b)
    assert Q=={0} and len(w)<=bound


def masks(p):
    a,b,f=example(p,0)
    m=2*p
    weights=[1,1,-1,-1]+[0]*(m-4)
    V=[]
    for _ in range(p):
        V.append(weights)
        weights=push(a,weights)
    for step,count in enumerate([2**(p+1)-2,2,0]):
        survivors=[]
        for x in product((0,1),repeat=m):
            if 0<sum(x)<m and all(sum(t*u for t,u in zip(x,y))==0 for y in V):
                survivors.append(x)
        assert len(survivors)==count
        if step==1:
            assert sorted(map(sum,survivors))==[1,m-1]
        V=V+[push(g,y) for g in (a,f) for y in V]


if __name__=='__main__':
    for p in range(5,32,2):
        for H in (0,1,p,2*p+1):
            check(p,H,True)
    for p in (5,7):
        masks(p)
    print('56 forward replays and two exhaustive binary layer checks passed.')
