"""Certify five-state pair rules over arbitrary finite alphabets by distance layers."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
from math import comb
import json
import sys


def members(mask):
    while mask:
        bit=mask & -mask
        yield bit.bit_length()-1
        mask ^= bit


def scan(n,threshold):
    Q=(1<<n)-1
    pairs=[(1<<i)|(1<<j) for i,j in combinations(range(n),2)]
    m=len(pairs)
    allpairs=(1<<m)-1
    pairid={s:i for i,s in enumerate(pairs)}
    tables=list(product(range(n),repeat=n))
    allmaps=(1<<len(tables))-1
    actions=[]
    hits=[[0]*(m+1) for _ in pairs]
    for a,f in enumerate(tables):
        row=[0]*(Q+1)
        for s in range(1,Q+1):
            low=s & -s
            row[s]=row[s-low] | 1<<f[low.bit_length()-1]
        actions.append(row)
        for p,v in enumerate(pairs):
            hits[p][pairid.get(row[v],m)] |= 1<<a
    @cache
    def hit(p,mask):
        if not mask:
            return 0
        low=mask & -mask
        return hits[p][low.bit_length()-1] | hit(p,mask-low)
    parts=[[sum(1<<p for p,v in enumerate(pairs) if v&s==v)
            for s in range(1,Q+1) if s.bit_count()==j] for j in range(n+1)]
    # Store all state relabellings as permutations on pair-set masks.
    perms=[]
    for perm in permutations(range(n)):
        order=[pairid[sum(1<<perm[i] for i in members(v))] for v in pairs]
        perms.append(tuple(sum(1<<order[p] for p in members(mask)) for mask in range(allpairs+1)))
    stats=Counter()
    hist=Counter()
    strict_examples=[]
    cover_records=[]
    def leaf(layers,legal,choices):
        stats['hard_profiles']+=1
        ds=[0]*(Q+1)
        for i,l in enumerate(layers,1):
            for p in members(l):
                ds[pairs[p]]=i
        alphabet_sets={0}
        for options in sorted(choices,key=int.bit_count):
            new=set()
            for subset in alphabet_sets:
                if subset & options:
                    new.add(subset)
                else:
                    for a in members(options):
                        new.add(subset | (1<<a))
            minimal=set()
            for subset in sorted(new,key=int.bit_count):
                if not any(b & subset == b for b in minimal):
                    minimal.add(subset)
            alphabet_sets=minimal
        for subset in alphabet_sets:
            letters=list(members(subset))
            def value(slack):
                @cache
                def cost(s):
                    if s.bit_count()==1:
                        return 0
                    return min(walk(p,s,ds[p]+slack) for p in pairs if p&s==p)
                @cache
                def walk(p,s,left):
                    if p.bit_count()==1:
                        return cost(s)
                    if ds[p]>left:
                        return 10000
                    return 1+min(walk(actions[a][p],actions[a][s],left-1) for a in letters)
                v=cost(Q)
                cost.cache_clear()
                walk.cache_clear()
                return v
            v0=value(0)
            v1=value(1) if v0>threshold else None
            hist[v0,v1]+=1
            cover_records.append(letters)
            if v1 is not None:
                strict_examples.append(dict(letters=[tables[i] for i in letters],G0=v0,G1=v1))
    def visit(layers,remain,legal,choices,group,stage_costs):
        level=len(layers)
        max_depth=level+remain.bit_count()
        # Each rank j has a first strictly compressing word of cost equal to
        # the nearest pair distance. Resolved uniform costs stay fixed.
        bounds=[c if c else min(max_depth,comb(n-j+2,2))
                for j,c in enumerate(stage_costs,2)]
        if sum(bounds)<=threshold:
            return
        if not remain:
            leaf(layers,legal,choices)
            return
        prev=layers[-1] if level else 1<<m
        possible=0
        for p in members(remain):
            if legal & hit(p,prev):
                possible |= 1<<p
        new_layer=possible
        while new_layer:
            if all(g[new_layer]>=new_layer for g in group):
                rest=remain^new_layer
                next_legal=legal
                for p in members(rest):
                    next_legal &= ~hit(p,prev)
                new_choices=[opt & next_legal for opt in choices]
                new_choices.extend(hit(p,prev)&next_legal for p in members(new_layer))
                if all(new_choices):
                    fees=[c if c else (level+1 if all(t&rest!=t for t in parts[j]) else 0)
                          for j,c in enumerate(stage_costs,2)]
                    visit(layers+(new_layer,),rest,next_legal,new_choices,
                          [g for g in group if g[new_layer]==new_layer],fees)
            new_layer=(new_layer-1)&possible
    visit((),allpairs,allmaps,[],perms,[0]*(n-1))
    return dict(n=n,limit=threshold,hard_profiles=stats['hard_profiles'],
                covers=sum(hist.values()),hist=[(a,b,num) for (a,b),num in hist.items()],
                require_slack=strict_examples,cover_table_ids=cover_records)


if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 5
    print(json.dumps(scan(n,(n-1)**2),separators=(',',':')))
