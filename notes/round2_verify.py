"""Specified-block and macro-automaton audit. Python 3.10+, no dependencies."""
from collections import deque, Counter
from itertools import accumulate, product
from random import Random
import json
from audit import reverse


def search(start, transitions, limit=None):
    paths = {start: ()}
    todo = deque([start])
    while todo:
        s = todo.popleft()
        if limit is not None and len(paths[s]) == limit:
            continue
        for i,t in enumerate(transitions(s)):
            if t not in paths:
                paths[t] = paths[s]+(i,)
                todo.append(t)
    return paths


def subset(s, maps):
    return [frozenset(f[q] for q in s) for f in maps]


def inspect(maps, blocks, counts, examples):
    n = len(maps[0])
    states = frozenset(range(n))
    owner = {q:i for i,B in enumerate(blocks) for q in B}
    assert set(owner)==states and len(owner)==sum(map(len,blocks))
    quot = []
    for f in maps:
        targets = [{owner[f[q]] for q in B} for B in blocks]
        assert all(len(t)==1 for t in targets)
        quot.append(tuple(next(iter(t)) for t in targets))
    if any(len(search(q,lambda z:[f[z] for f in maps]))<n for q in states):
        return
    distances = reverse(maps)
    if (1<<n)-1 not in distances:
        return
    counts["SC_sync"]+=1
    L=distances[(1<<n)-1]
    paths=search(states,lambda s:subset(s,maps))
    shortest=min((w for s,w in paths.items() if len(s)==1),key=len)
    assert len(shortest)==L
    def witness(i,**extra):
        return dict(maps=maps,blocks=blocks,target=i,L=L,word=shortest,
                    distances=[distances[s] for s in range(1,1<<n)],**extra)
    if L>(n-1)**2:
        examples.setdefault("original",witness(None))
    for i,B in enumerate(blocks):
        X=frozenset(B)
        counts["blocks"]+=1
        p=min(len(w) for s,w in paths.items() if s<=X)
        qp=search(frozenset(range(len(blocks))),lambda s:subset(s,quot))
        assert p==len(qp[frozenset([i])])
        entries=[s for s,w in paths.items() if s<=X and len(w)==p]
        # Every possible image of a shortest targeted quotient word appears:
        # a shorter route to that image would contradict p.
        for s in entries:
            if len(s)!=4: continue
            ps=search(s,lambda z:subset(z,maps))
            cost=min(len(w) for t,w in ps.items() if len(t)<4)
            B3=sum((len(b)-1)**2 for b in blocks)
            counts["four_entries"]+=1
            if s==X:
                counts["full_four_entries"]+=1
                assert p+cost+B3 <= (n-1)**2
            if p+cost+B3>(n-1)**2:
                examples.setdefault("entry_budget",witness(i,p=p,S=sorted(s),cost=cost,
                    endpoints=[(sorted(t),distances[sum(1<<q for q in t)]) for t,w in ps.items() if len(w)==cost and len(t)<4]))
        ret=[]
        for q in states:
            w=search(owner[q],lambda j:[f[j] for f in quot])[i]
            for l in w: q=maps[l][q]
            ret.append(q)
        tuples=search(tuple(B),lambda t:[tuple(f[q] for q in t) for f in maps],n-len(B)-len(blocks)+2)
        macros=set(tuple(B.index(ret[q]) for q in t) for t in tuples)
        local=search(frozenset(range(len(B))),lambda s:subset(s,macros))
        lengths=[len(w) for s,w in local.items() if len(s)==1]
        assert lengths
        assert distances[sum(1<<q for q in B)] <= (n-len(B)+1)*min(lengths)
        for h in range(2,len(B)):
            limit=min(n-len(B)-len(blocks)+2,
                      max(len(blocks)-1,n-len(B)-h*(len(blocks)-1)+1))
            restricted={tuple(B.index(ret[q]) for q in t)
                        for t,w in tuples.items() if len(w)<=limit}
            ranks=search(frozenset(range(len(B))),lambda s:subset(s,restricted))
            assert min(map(len,ranks))<=h
        ps=search(X,lambda z:subset(z,maps))
        rw=min((w for s,w in ps.items() if s<X),key=len) if len(B)>1 else ()
        if len(rw)>len(blocks)*(len(B)*(len(B)-1)//2+1):
            examples.setdefault("fast_return",witness(i,return_word=rw))


if __name__=="__main__":
    rng=Random(727); counts=Counter(); examples={}
    # Full enumeration for the fixed partition {0,1},{2,3}, ordered letters.
    blocks=[[0,1],[2,3]]
    funcs=[f for f in product(range(4),repeat=4) if all(len({f[q]//2 for q in b})==1 for b in blocks)]
    for maps in product(funcs,repeat=2):
        inspect(maps,blocks,counts,examples)
    print("complete",len(funcs)**2,dict(counts))
    counts.clear()
    for sizes in [(4,2),(4,4),(4,7),(3,5),(2,6),(4,3,4)]:
        blocks=[list(range(b-s,b)) for b,s in zip(accumulate(sizes),sizes)]
        for k in range(320):
            maps=[]
            for _ in range(2+k%2):
                f=[]
                for B in blocks:
                    dest=rng.choice(blocks)
                    f.extend(rng.choices(dest,k=len(B)))
                maps.append(f)
            inspect(maps,blocks,counts,examples)
    print("sample",1920,dict(counts))
    # Two blocks. x swaps blocks, b rotates the large one, c enters it
    # from either block. Adjacent states retain opposite parity until wrap.
    k=7
    large=list(range(2,2+k))
    rotate=[2+(i+1)%k for i in range(k)]
    hard=[[2,3]+[i%2 for i in range(k)], [0,1]+rotate, [2,3]+rotate]
    inspect(hard,[[0,1],large],Counter(),examples)
    print(json.dumps(examples))
