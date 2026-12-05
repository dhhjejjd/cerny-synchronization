"""Direct labelled enumeration for all four-state alphabets of pair diameter six."""
from collections import Counter, deque
from itertools import combinations, permutations, product
from functools import cache


def bfs(maps,s):
    todo=deque([(s,0)])
    seen={s}
    while todo:
        t,d=todo.popleft()
        if len(t)==1:
            return d
        for f in maps:
            u=tuple(sorted({f[x] for x in t}))
            if u not in seen:
                todo.append((u,d+1))
                seen.add(u)
    return None


def main():
    pairs=tuple(combinations(range(4),2))
    tables=tuple(product(range(4),repeat=4))
    ids={p:i for i,p in enumerate(pairs)}
    pair_images=[tuple(ids.get(tuple(sorted((f[i],f[j]))),6) for i,j in pairs)
                 for f in tables]
    hist=Counter()
    profiles=0
    max_choices=0
    for ranking in permutations(range(1,7)):
        d=ranking+(0,)
        legal=[i for i,row in enumerate(pair_images) if all(d[p]<=1+d[q] for p,q in enumerate(row))]
        covers={i:sum(1<<p for p,q in enumerate(pair_images[i]) if d[p]==1+d[q]) for i in legal}
        union=0
        for bits in covers.values():
            union |= bits
        if union!=63:
            continue
        max_choices=max(max_choices,len(legal))
        profiles+=1
        for size in range(1,len(legal)+1):
            for selected in combinations(legal,size):
                mask=0
                for a in selected:
                    mask |= covers[a]
                if mask != 63:
                    continue
                maps=[tables[a] for a in selected]
                assert tuple(bfs(maps,p) for p in pairs)==ranking
                @cache
                def g(s):
                    if len(s)==1:
                        return 0
                    best=10**6
                    for p in combinations(s,2):
                        todo=[(p,s)]
                        while todo:
                            q,t=todo.pop()
                            if len(q)==1:
                                best=min(best,d[ids[p]]+g(t))
                                continue
                            for f in maps:
                                u=tuple(sorted({f[x] for x in q}))
                                if d[ids[q]]==1+d[ids.get(u,6)]:
                                    todo.append((u,tuple(sorted({f[x] for x in t}))))
                    return best
                val=g((0,1,2,3))
                hist[bfs(maps,(0,1,2,3)),val]+=1
                g.cache_clear()
    print('labelled profiles',profiles,'largest number of legal maps',max_choices)
    print('distinct labelled alphabets',sum(hist.values()),'hist (L,G)',sorted(hist.items()))
    assert max(g for l,g in hist)==9

if __name__=='__main__':
    main()
