"""Counterexamples to local length budgets. Python 3, standard library."""
from collections import deque
from itertools import product
from random import Random

def tables(maps, reverse):
    n=len(maps[0])
    return [tuple(sum(1<<i for i in range(n) if (1<<f[i])&s)
                  if reverse else sum(1<<i for i in {f[j] for j in range(n) if (1<<j)&s})
                  for s in range(1<<n)) for f in maps]

def paths(start, tables):
    seen={start:''}
    todo=deque([start])
    while todo:
        s=todo.popleft()
        for x, t in zip('ab',tables):
            v=t[s]
            if v not in seen:
                seen[v]=seen[s]+x
                todo.append(v)
    return seen

def inspect(f,g,needed):
    n=len(f)
    Q=(1<<n)-1
    F=tables((f,g),False)
    if len(paths(1,F))!=n or any(1 not in paths(1<<i,F) for i in range(n)):
        return {}
    walk=paths(Q,F)
    resets=[w for s,w in walk.items() if s.bit_count()==1]
    if not resets:
        return {}
    L=min(map(len,resets))
    out={}
    if 'F' in needed:
        # Best length when every rank plateau has length at most n,
        # including the letter decreasing the rank.
        todo=deque([(Q,0,0)])
        seen={(Q,0)}
        capped=None
        while todo:
            s,k,d=todo.popleft()
            if s.bit_count()==1:
                capped=d
                break
            for t in F:
                v=t[s]
                age=k+1 if v.bit_count()==s.bit_count() else 0
                if k+1<=n and (v,age) not in seen:
                    seen.add((v,age))
                    todo.append((v,age,d+1))
        if capped is None or capped>L:
            out['F']=(L,min(resets,key=len),capped)
    if 'R' in needed:
        R=tables((f,g),True)
        for i in range(n):
            for s,p in paths(1<<i,R).items():
                if not s or s==Q: continue
                options=[w for v,w in paths(s,R).items() if v.bit_count()>s.bit_count()]
                w=min(options,key=len)
                if len(w)>n:
                    out['R']=(i,s,p[::-1],w[::-1],len(w))
                    return out
    return out

def run():
    rng=Random(18)
    needed={'F','R'}
    for n in range(3,9):
        maps=list(product(range(n),repeat=n)) if n<=4 else None
        pairs=((f,g) for j,f in enumerate(maps) for g in maps[j:]) if maps else (
            (tuple(rng.randrange(n) for _ in range(n)),tuple(rng.randrange(n) for _ in range(n)))
            for _ in range(50000))
        for f,g in pairs:
            for k,v in inspect(f,g,needed).items():
                print(k,n,f,g,v,flush=True)
                needed.remove(k)
            if not needed: return

def reverse_budget(f,g):
    # Every new *record* cardinality must be reached within n steps.
    # Intermediate moves may lose cardinality. Target singleton is free.
    n=len(f)
    full=(1<<n)-1
    R=tables((f,g),True)
    seeds=[(1<<i,1,0) for i in range(n)]
    seen=set(seeds)
    todo=deque(seeds)
    while todo:
        s,record,k=todo.popleft()
        if s==full: return True
        if k==n: continue
        for t in R:
            v=t[s]
            if not v: continue
            size=v.bit_count()
            nxt=(v,max(record,size),0 if size>record else k+1)
            if nxt not in seen:
                todo.append(nxt)
                seen.add(nxt)
    return False

if __name__=='__main__':
    run()
    for n in range(2,5):
        maps=list(product(range(n),repeat=n))
        strong_sync=failures=0
        for j,f in enumerate(maps):
            for g in maps[j:]:
                F=tables((f,g),False)
                if len(paths(1,F))!=n or any(1 not in paths(1<<i,F) for i in range(n)):
                    continue
                if not any(s.bit_count()==1 for s in paths((1<<n)-1,F)):
                    continue
                strong_sync+=1
                failures+=not reverse_budget(f,g)
        print('reverse record budget',n,strong_sync,failures)
