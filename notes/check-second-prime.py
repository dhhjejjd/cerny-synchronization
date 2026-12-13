"""Exact checks for second-prime.md. Run with Python 3.10+ and assertions."""
from itertools import product


def activity(h):
    energies = {}
    for d in range(1,len(h)+1):
        if len(h) % d == 0:
            energies[d] = d*sum(sum(h[i::d])**2 for i in range(d)) - sum(
                v for k,v in energies.items() if d % k == 0)
            assert energies[d] >= 0
    return {d for d,v in energies.items() if v}


def example():
    n = 45
    h = [1,-1,0,0,0]*9
    for i,w in ((3,1),(18,-1),(12,-1),(27,1)):
        h[i] += w
    assert activity(h) == {5,45}
    f = [i for i,w in enumerate(h) for _ in range(w+1)]
    assert len(f) == n
    # Pair automaton using just the reflections and f.
    A = [[(-x)%n for x in range(n)], [(1-x)%n for x in range(n)], f]
    merged = {(x,x) for x in range(n)}
    while True:
        extra = {(x,y) for x in range(n) for y in range(n)
                 if any((a[x],a[y]) in merged for a in A)}-merged
        if not extra:
            break
        merged |= extra
    assert len(merged) == n*n
    full = (1<<n)-1
    def mask(xs):
        return sum(1<<x for x in xs)
    # Enumerate all row-only or column-only binary functions on each block.
    blocks = []
    for r in range(3):
        blocks.append({mask(x for x in range(r,n,3) if (bits >> ((x%t)//3))&1)
                       for t in (9,15) for bits in range(1<<(t//3))})
    assert all(len(B)==38 for B in blocks)
    cols = [mask(range(r,n,5)) for r in range(5)]
    def pre(S,a):
        return mask(i for i,j in enumerate(a) if S>>j&1)
    def rot(S):
        return ((S>>1) | ((S&1)<<(n-1))) & full
    def hit(S):
        T = S
        for _ in range(n):
            if pre(T,f).bit_count() > S.bit_count():
                return True
            T = rot(T)
        return False
    count = direct = two = 0
    for a,b,c in product(*blocks):
        S = a|b|c
        if S in (0,full):
            continue
        if len({(S&C).bit_count() for C in cols}) > 1:
            direct += 1
            assert hit(S)
            continue
        count += 1
        # Each first pullback preserves size. Look for a second correlation.
        T = S
        for _ in range(n):
            U = pre(T,f)
            assert U.bit_count() == S.bit_count()
            if hit(U):
                two += 1
                break
            T = rot(T)
    print('grid targets, shared order, missed, two f witnesses',
          direct+count, direct, count, two)
    assert two == count > 0


def arithmetic():
    count = 0
    for p,q in product((3,5,7,11,13),repeat=2):
        if p == q:
            continue
        for a in range(1,9):
            P = p**a
            for i,b in product(range(a+1),repeat=2):
                g,R = p**i,p**b
                B = 0 if i==0 else (q-1)*(g-g//p)
                A = 0 if b==0 else R-R//p
                if i:
                    assert q*g-B <= (q-1)*B
                    assert (q-1)*(g//p) <= (q-1)*B
                    if b<=i:
                        assert q*(g//p) <= (q-1)*B
                        assert A//(p-1) <= (q-1)*B
                assert (P-P//p)*A >= (P-1)*(A//(p-1))
                assert ((q-1)*P-1)*B >= (P-1)*(q-1)*B
                count += 1
    print('arithmetic tuples',count)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    arithmetic()
    example()


