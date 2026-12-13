"""Exact checks for boundary-cone.md. Standard library, Python 3.10+."""
from itertools import product


def energy(v):
    E = {}
    for d in range(1,len(v)+1):
        if len(v)%d == 0:
            E[d] = d*sum(sum(v[i::d])**2 for i in range(d))-sum(
                x for j,x in E.items() if d%j == 0)
    return {d for d,x in E.items() if x}


def push(f,v):
    w = [0]*len(f)
    for x,y in enumerate(f):
        w[y] += v[x]
    return w


def example(a,reverse):
    n = 11*3**a
    m = 297
    h = [0]*m
    for d,s in [(33,0),(297,1)]:
        for i in range(0,m,d):
            for x,w in [(0,1),(d//3,-1),(d//11,-1),(d//3+d//11,1)]:
                h[i+s+x] += w
    assert min(h)==-1 and max(h)==1 and energy(h)=={33,297}
    v = h[-4:]+h[:-4]
    assert h[18:21]==[0,0,0] and v[18:21]==[1,0,0]
    assert all(v[x]==0 for x,t in enumerate(h) if t<0)
    h *= n//m
    v *= n//m
    f = list(range(n))
    f[18:21] = 19,20,18
    source = [i for i,w in enumerate(h) if w<0]
    dest = [i for i,w in enumerate(h) if w>0]
    assert len(source)==len(dest)==20*(n//m)
    for x,y in zip(source,sorted(dest,reverse=reverse)):
        f[x] = y
    assert [x-1 for x in push(f,[1]*n)] == h
    edge = [int(i==19)-int(i==18) for i in range(n)]
    assert [x-y for x,y in zip(push(f,v),v)] == edge
    assert len(energy(edge))==sum(n%d==0 for d in range(2,n+1))
    # h_(f rotation f) computed directly on inputs.
    direct = [-1]*n
    for x in range(n):
        direct[f[(f[x]+4)%n]] += 1
    assert direct == [x+y+z for x,y,z in zip(h,v,edge)]
    old = 1+(n-2)*296+(n-201)*(n-81)
    new = 1
    for k in range(2,n):
        s = min(k,n-k)
        if a==4 and s<m:
            new += n+((m-s)//3 if s%3==0 else m//11)
        else:
            new += n+m-s
    assert new <= (n-1)**2 < old
    if not reverse:
        print(n, len(set(f)), old, new)


def local():
    # All Boolean masks at small even and odd sizes, every adjacent edge.
    count = 0
    for n in range(3,11):
        for mask in product((0,1),repeat=n):
            if not 0<sum(mask)<n:
                continue
            b = max(len(run) for run in ''.join(map(str,mask*2)).replace('0',' ').split()
                    + ''.join(map(str,mask*2)).replace('1',' ').split())
            for sign in (1,-1):
                for x in range(n):
                    assert any(mask[(sign*x+i)%n] != mask[(sign*(x+1)+i)%n]
                               for i in range(b))
                    count += 1
    print('boundary tests',count)


def pointed():
    for k in range(1,8):
        n = 4*k+3
        z = 2*k+1
        A = [[-i%n for i in range(n)], [(1-i)%n for i in range(n)],
             [z]+list(range(1,n))]
        far = [min(abs(i-z),abs(i-z-1))<=k for i in range(n)]
        for w in product(range(3),repeat=k+1):
            image = list(range(n))
            for a in w:
                image = [A[a][x] for x in image]
            assert (sum(far[x] for x in image)>sum(far)) == (2 in w)
    print('pointed examples passed')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    pointed()
    local()
    for a in (4,5,6):
        for reverse in (False,True):
            example(a,reverse)

