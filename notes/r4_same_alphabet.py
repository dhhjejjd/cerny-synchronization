"""Exact spot checks of alphabet-preserving clock dilation by direct subset search."""
from r3_e import shortest
from r4_slack import solve


BASE = ((4,3,2,1,0,0),(5,4,3,2,0,1))


def dilate(maps, tick, t):
    n = len(maps[tick])
    assert t >= 2 and len(set(maps[tick])) == n
    def target(a,q,i):
        if i == t-1:
            return t*maps[a][q]
        return t*q+(i+1 if a == tick else 0)
    return [tuple(target(a,q,i) for q in range(n) for i in range(t))
            for a in range(len(maps))]


if __name__ == '__main__':
    for t in (1,2,3):
        maps = BASE if t == 1 else dilate(BASE,1,t)
        full = frozenset(range(len(maps[0])))
        w = shortest(maps,full)
        for state in full:
            reachable = {state}
            for _ in full:
                reachable |= {f[q] for f in maps for q in reachable}
            assert reachable == full
        values = [solve(maps,h)[0] for h in (0,1)]
        assert len(w) == 11*t+int(t>1)
        assert values[0] == 16*t+int(t>1)
        if t>1:
            assert values[1] == values[0]
        print(t, len(full), len(w), values, w)
