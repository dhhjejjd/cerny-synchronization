from itertools import combinations, product


def profile(n,plus,minus):
    v=[0]*n
    for x in plus: v[x]+=1
    for x in minus: v[x]-=1
    assert sum(v)==0 and min(v)==-1
    active=set()
    bad=set()
    for d in range(2,n+1):
        if n%d: continue
        a=[sum(v[i::d]) for i in range(d)]
        if not any(a): continue
        for r in (3,5):
            if d%r: continue
            m=d//r
            a=[r*a[i]-sum(a[i%m::m]) for i in range(d)]
        (active if any(a) else bad).add(d)
    assert all((d in bad)==(d not in active and any(d%e==0 for e in active))
               for d in range(2,n+1) if n%d==0)
    if bad:
        d=max(bad)
        assert all(d%x==0 for x in bad)
        assert any(d%x==0 and x%15!=0 for x in active)
        assert all(len({z%x for z in plus})==3 and
                   len({z%(x//3) for z in plus})==1 for x in bad)
        if d<n: assert n in active
    return sorted(active),sorted(bad)

def weights(p,q,d):
    m=d//p
    l=d//(p*q)
    phi=l*(p-1)*(q-1)
    a=[0]*(d-phi)
    for i,j in product(range(m),range(p)):
        a[i+j*l]+=1
    assert min(a)>0
    for r in (p,q):
        totals=[sum(a[i::d//r]) for i in range(d//r)]
        assert len(set(totals))==1
    for n in (d,d*p,d*q):
        for r in (p,q):
            assert (n-n//r-1)*phi >= (n//r-1)*(d-phi-1)

if __name__=='__main__':
    count=exceptions=0
    for s in (1,2,3):
        for plus in combinations(range(15),s):
            for minus in combinations(sorted(set(range(15))-set(plus)),s):
                _,bad=profile(15,plus,minus)
                count+=1
                exceptions+=bool(bad)
    print('balanced unit patterns',count,'exceptions',exceptions)
    for p,q in [(3,5),(3,7),(5,7),(7,11)]:
        for i,j in product(range(1,4),repeat=2):
            weights(p,q,p**i*q**j)
    print('weight tests',36)
    assert profile(225,[0,3,6],[1,4,16])[1]==[9]
    for r in (3,5,7):
        for j in (2,3,4):
            d=r**j
            F=d-d//r
            assert all(len(range(i,d-F,d//r))==1 for i in range(d//r))
            assert (d-d//r-1)*F >= (d//r-1)*(d-F-1)
    print('pure gap and 9 pure weights checked')
    for n in (45,225,675):
        plus=[0,15,30]
        minus=[3,18,33 if n==45 else 78]
        print(n,profile(n,plus,minus))
