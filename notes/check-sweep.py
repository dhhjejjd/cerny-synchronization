"""Check local set inclusions and replay on the original state set."""
from importlib import import_module

letters=import_module("check-stretch").letters
small={3: [0, 1, 4, 6, 8, 10, 11, 14, 15, 17, 19, 21, 24, 25, 28, 30, 32, 35, 36], 5: [0, 1, 4, 5, 9, 11, 13, 18, 19, 20, 22, 26, 28, 32, 33, 34, 36, 39, 42, 43, 45, 47, 49, 50, 51, 53, 55, 56, 59, 60, 62, 64, 65, 66, 67, 68, 70, 72, 73, 75, 76], 7: [0, 1, 4, 7, 8, 9, 10, 16, 17, 18, 19, 20, 26, 27, 29, 30, 33, 36, 37, 39, 43, 47, 52, 53, 55, 57, 58, 61, 62, 63, 65, 67, 69, 71, 72, 73, 74, 77, 80, 81, 82, 83, 85, 87, 89, 90, 91, 93, 94, 95, 97, 100, 101, 102, 104, 105, 106, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 120, 122, 123, 124, 125, 127, 128]}

def positions(m):
    if m in small:
        yield from small[m]
        return
    yield from [2,6,m+2,m+6,3*m,3*m+4,4*m+6,5*m,5*m+6,6*m+2]
    t=8*m
    for _ in range(m-5):
        yield from (t+x for x in [2,8,m,m+2,m+4,m+8])
        t+=2*m+2
    yield from (t+x for x in [2,4,m+2,m+4,m+6,3*m+2,3*m+6,4*m+2,4*m+4,
                                5*m,5*m+6,6*m+2,7*m+6,8*m+2,8*m+4,9*m+6,11*m+6])


def local(S,ops):
    for i,p in ops:
        x,y,z,u,v=3*i,3*i+p,3*i+3-p,3*i+3,3*i+3+p
        f={x:v,y:v,z:y,u:z,v:x}
        S={f.get(k,k) for k in S}
    return S


def check_local():
    K={0,2,3,4,5,8,9,11,14}
    init=[(1,1),(3,1),(1,2),(3,2),(0,2),(2,2),(3,1),(0,2),(3,2),(1,1)]
    step=[(1,1),(4,1),(0,2),(1,2),(2,2),(4,2)]
    end=[(1,1),(2,1),(1,2),(2,2),(3,2),(1,2),(3,2),(1,1),(2,1),
         (0,2),(3,2),(1,1),(3,2),(1,1),(2,1),(3,2),(3,2)]
    assert local(set(range(15)),init)==K
    assert local(K|{15,16,17},step)<={x+3 for x in K}
    assert local(K,end)=={14}


def verify(m):
    times=list(positions(m))
    assert all(x<y for x,y in zip(times,times[1:]))
    length=times[-1]+1
    assert length<=2*m*m+11*m-3<(3*m-1)**2
    a,b=letters(m)
    S=set(range(3*m))
    prev=-1
    for t in times:
        gap=t-prev-1
        if m<=25:
            for _ in range(gap):
                S={a[x] for x in S}
        else:
            S={(x-gap)%m if x<m else m+(x-m-gap)%(2*m) for x in S}
        S={b[x] for x in S}
        prev=t
    assert len(S)==1
    if m>=9:
        assert length==2*m*m+11*m-3 and len(times)==6*m-3
    if m<=15:
        print(m,3*m,length,S)


if __name__=='__main__':
    check_local()
    for m in range(3,202,2):
        verify(m)
