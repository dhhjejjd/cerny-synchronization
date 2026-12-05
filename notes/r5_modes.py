"""Direct exact tests of the matched encoding/decoding bound."""
from itertools import product
from collections import deque
import json


def shortest(tables,S,done):
    queue=deque([(S,())])
    seen={S}
    while queue:
        s,w=queue.popleft()
        if done(s):
            return w
        for i,f in enumerate(tables):
            t=frozenset(f[x] for x in s)
            if t not in seen:
                queue.append((t,w+(i,)))
                seen.add(t)
    return None


def scan():
    X=frozenset((0,1))
    Y=frozenset((2,3))
    Q=X|Y
    within=[row for target in (X,Y) for row in product(target,repeat=2)]
    allmaps=[a+b for a,b in product(within,repeat=2)]
    count=0
    witness=None
    reset=lambda s:len(s)==1
    for tables in product(allmaps,repeat=2):
        w=shortest(tables,Q,reset)
        if w is None:
            continue
        if any(shortest(tables,frozenset([x]),lambda s:s=={y}) is None for x in Q for y in Q):
            continue
        for enc,dec in product(tables,repeat=2):
            if not (all(enc[x] in Y and dec[enc[x]]==x for x in X)
                    and all(dec[y] in X for y in Y)):
                continue
            virtual=[]
            for f in tables:
                for source in (X,Y):
                    mapping={}
                    for y in Y:
                        u=f[dec[y] if source==X else y]
                        mapping[y]=enc[u] if u in X else u
                    virtual.append(mapping)
            p=shortest(tables,Q,lambda s:s<=Y)
            v=shortest(virtual,Y,reset)
            assert p is not None and v is not None
            assert len(w)<=len(p)+2*len(v)
            count+=1
            if witness is None and len(w)>len(p)+len(v):
                witness=dict(tables=tables,enc=enc,dec=dec,entry=p,word=w,vm_word=v)
    print(json.dumps(dict(ordered_table_pairs=len(allmaps)**2,
                          matched_choices_sc_sync=count,naive_failure=witness)))


if __name__=='__main__':
    scan()
