"""Gluing only matched cross-block states. Check virtual distance by direct BFS."""
from itertools import product
from random import Random
from collections import Counter
from r5_modes import shortest


def check(X,Y,tables,enc,dec):
    matched={x for x in X if dec[enc[x]]==x}
    if not matched:
        return False
    # Physical state labels of X and Y are disjoint. Relabel only matched X.
    stored={q:(enc[q] if q in matched else q) for q in X|Y}
    V=frozenset(stored.values())
    virtual=[]
    for f in tables:
        for source in (X,Y):
            row={}
            for q in X|Y:
                align=q if q in source else (dec[q] if source==X else enc[q])
                target=stored[f[align]]
                assert row.setdefault(stored[q],target)==target
            virtual.append(row)
    goal=lambda s:len(s)==1
    w=shortest(tables,X|Y,goal)
    if w is None:
        return False
    vw=shortest(virtual,V,goal)
    entry=shortest(tables,X|Y,lambda s:s<=X or s<=Y)
    assert vw is not None and entry is not None
    real=set(X|Y)
    for a in entry:
        real={tables[a][q] for q in real}
    word=list(entry)
    for a in vw:
        source=(X,Y)[a%2]
        if not real<=source:
            route=dec if source==X else enc
            real={route[q] for q in real}
            word.append(tables.index(route))
        f=tables[a//2]
        real={f[q] for q in real}
        word.append(a//2)
    assert len(real)==1 and len(w)<=len(word)<=len(entry)+2*len(vw)
    return len(matched)


if __name__=='__main__':
    rng=Random(905)
    for k,s in [(2,2),(3,4),(4,5)]:
        X=frozenset(range(k));Y=frozenset(range(k,k+s))
        counts=Counter()
        if k==2:
            local=[p for T in (X,Y) for p in product(sorted(T),repeat=k)]
            inputs=product([a+b for a,b in product(local,repeat=2)],repeat=2)
        else:
            def sample():
                for _ in range(500):
                    yield [tuple(rng.choices(sorted(rng.choice((X,Y))),k=k)
                                 +rng.choices(sorted(rng.choice((X,Y))),k=s)) for _ in range(4)]
            inputs=sample()
        total=0
        for maps in inputs:
            total+=1
            for f,g in product(maps,repeat=2):
                if all(f[x] in Y for x in X) and all(g[y] in X for y in Y):
                    t=check(X,Y,maps,f,g)
                    if t:
                        counts[t]+=1
        print((k,s),'table tuples',total,'sync matched choices, by overlap',dict(sorted(counts.items())))
