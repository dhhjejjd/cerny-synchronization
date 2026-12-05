"""Test a cut bridge without assuming that the machine is congruence-simple."""
from itertools import combinations, product


def components(n, edges):
    labels=list(range(n))
    for p,q in edges:
        a,b=labels[p],labels[q]
        if a!=b:
            labels=[a if c==b else c for c in labels]
    return tuple(labels)


def test(maps, S, cut):
    n=len(maps[0]); r=len(S); c=len(set(cut))
    # Initial S already crosses, or r<=n-c+1.
    horizon=max(0,n-r+2-c)
    edges=set(combinations(S,2))
    for depth in range(horizon+1):
        if any(cut[p]!=cut[q] for p,q in edges):
            return 'cross'
        partition=components(n,edges)
        following=edges | {tuple(sorted((f[p],f[q]))) for f in maps for p,q in edges}
        enlarged=components(n,following)
        same=all((partition[p]==partition[q])==(enlarged[p]==enlarged[q])
                 for p,q in combinations(range(n),2))
        if same:
            assert 1<len(set(partition))<n
            assert all(partition[f[p]]==partition[f[q]] for f in maps
                       for p,q in combinations(range(n),2) if partition[p]==partition[q])
            return 'congruence'
        edges=following
    raise AssertionError((maps,S,cut))


if __name__=='__main__':
    from collections import Counter
    n=3
    maps=list(product(range(n),repeat=n)); counts=Counter()
    cuts=[(0,0,1),(0,1,0),(0,1,1),(0,1,2)]
    for fs in product(maps,repeat=2):
        for r in (2,3):
            for S in combinations(range(n),r):
                for cut in cuts:
                    counts[test(fs,S,cut)]+=1
    print('all ordered ternary-state binary tables, subsets and cuts:',counts)
