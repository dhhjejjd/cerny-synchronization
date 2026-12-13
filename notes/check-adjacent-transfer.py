"""Exact checks for adjacent-transfer.md. Python 3.10+, standard library."""
from itertools import product


def energy(v):
    E = {}
    for d in range(1,len(v)+1):
        if len(v)%d==0:
            E[d] = d*sum(sum(v[i::d])**2 for i in range(d))-sum(
                x for j,x in E.items() if d%j==0)
            assert E[d]>=0
    return {d for d,x in E.items() if x}


def obstruction(a):
    m = 297
    n = 3**a*11
    h = [0]*n
    for d,shift in [(33,0),(297,1)]:
        for i in range(0,n,d):
            for x,w in [(0,1),(d//3,-1),(d//11,-1),(d//3+d//11,1)]:
                h[i+shift+x] += w
    assert min(h)>=-1 and sum(h)==0 and energy(h)=={33,297}
    # A shift with distinct entries at the two exchanged positions.
    for i in range(m):
        if h[i]!=h[(i+1)%n]:
            v = h[i:]+h[:i]
            v[0],v[1] = v[1],v[0]
            break
    assert energy(v)|{33,297} == {d for d in range(2,n+1) if n%d==0}
    F,R = 80,200
    old = 1+(n-2)*(m-1)+(n-1-R)*(n-F-1)
    new = 1+sum(n-min(k,n-k)+m for k in range(2,n))
    assert old-(n-1)**2 == 16*n+15689
    if a==4:
        new = 1
        for k in range(2,n):
            s = min(k,n-k)
            new += n+(m-s if s>=m else ((m-s)//3 if s%3==0 else m//11))
    assert new<=(n-1)**2
    print(n,'layer',old,'square',(n-1)**2,'boundary',new)


def masks(m,q):
    # Generate every binary mask missing the primitive order by block axes.
    g = m//(3*q)
    blocks = []
    for z in range(g):
        blocks.append({sum(1<<x for x in range(z,m,g) if bits>>((x//g)%t)&1)
                       for t in (3,q) for bits in range(1<<t)})
    count = 0
    for pieces in product(*blocks):
        M = sum(pieces)
        if not M:
            continue
        k = M.bit_count()
        # Initial empty run. All rotations are also enumerated.
        r = (M&-M).bit_length()-1
        assert 3*r<=m-k
        if k%3:
            assert q*r<=m
        if m<=33:
            assert m not in energy([(M>>x)&1 for x in range(m)])
        count += 1
    print('modulus, nonempty masks',m,count)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    for a in (4,5,6):
        obstruction(a)
    for m,q in ((15,5),(21,7),(33,11),(45,5)):
        masks(m,q)


