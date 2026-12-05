"""Exhaust every possible four-state obstruction to G > 9, any finite alphabet."""
from functools import cache
from itertools import combinations, permutations, product
from collections import Counter


def profile_representatives(pairs):
    changes = [tuple(pairs.index(tuple(sorted((f[i],f[j])))) for i,j in pairs)
               for f in permutations(range(4))]
    for profile in permutations(range(1,7)):
        if profile == min(tuple(profile[i] for i in c) for c in changes):
            yield profile


def minimal_covers(choices):
    # One bit per distinct letter table. Keep all inclusion-minimal partial covers.
    covers = {0}
    for choices_here in sorted(choices,key=len):
        candidates = {c | 1<<a for a in choices_here for c in covers}
        minimal = set()
        for c in sorted(candidates,key=int.bit_count):
            if all(c & b != b for b in minimal):
                minimal.add(c)
        covers = minimal
    return covers


def main():
    pairs = list(combinations(range(4),2))
    pair_masks = [1<<i | 1<<j for i,j in pairs]
    tables = list(product(range(4),repeat=4))
    action = [[sum(1<<y for y in {f[x] for x in range(4) if s>>x&1})
               for s in range(16)] for f in tables]
    unique = valid = checked = 0
    hist = Counter()
    for profile in profile_representatives(pairs):
        unique += 1
        distance = {1<<x:0 for x in range(4)} | dict(zip(pair_masks,profile))
        legal = [a for a,row in enumerate(action)
                 if all(distance[p] <= 1+distance[row[p]] for p in pair_masks)]
        options = [[a for a in legal if distance[action[a][p]]+1 == distance[p]]
                   for p in pair_masks]
        if not all(options):
            continue
        valid += 1
        for bits in minimal_covers(options):
            alphabet = [a for a in legal if bits>>a&1]
            @cache
            def follow(p,s):
                if distance[p] == 0:
                    return price(s)
                return min(follow(action[a][p],action[a][s]) for a in alphabet
                           if distance[action[a][p]]+1 == distance[p])
            @cache
            def price(s):
                if s.bit_count() == 1:
                    return 0
                return min(distance[p]+follow(p,s) for p in pair_masks if p&s == p)
            g = price(15)
            hist[g] += 1
            checked += 1
            price.cache_clear()
            follow.cache_clear()
    print('state-orbit profiles',unique,'realizable',valid,'minimal covers',checked)
    print('G histogram on minimal covers (per representative)',sorted(hist.items()))
    assert max(hist)==9


if __name__=='__main__':
    main()
