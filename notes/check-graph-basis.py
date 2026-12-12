"""Exact checks for graph-basis.md. Run with Python 3 without -O."""
from itertools import combinations, product, permutations
from pathlib import Path
import runpy

here=Path(__file__).parent
old=runpy.run_path(str(here/"check-shortest-cuts.py"))
det=runpy.run_path(str(here/"check-arc-basis.py"))["determinant"]

def graphs(n):
    edges=list(combinations(range(n),2))
    for bits in range(1<<len(edges)):
        if bits.bit_count()<n-1:continue
        adj=[set() for _ in range(n)]
        for i,(x,y) in enumerate(edges):
            if bits>>i&1:
                adj[x].add(y)
                adj[y].add(x)
        todo=[0]
        for x in todo:todo.extend(sorted(adj[x]-set(todo)))
        if len(todo)==n:yield adj

def paths(adj,x,U):
    todo=[x]
    P={x:[{x}]}
    d={x:0}
    for z in todo:
        for y in sorted(adj[z]&U):
            if y not in d:
                todo.append(y)
                d[y]=d[z]+1
                P[y]=[]
            if d[y]==d[z]+1:
                P[y].extend(p|{y} for p in P[z])
    return P

def choices(adj):
    Q=set(range(len(adj)))
    options=[]
    for x in sorted(Q):
        P=paths(adj,x,Q)
        for y in range(x+1,len(adj)):
            options.append([(x,y,Q-p) for p in P[y]])
    return product(*options)

def cycle(adj):
    for k in range(3,len(adj)+1):
        for c in permutations(range(len(adj)),k):
            if c[0]==min(c) and all(c[i-1] in adj[c[i]] for i in range(k)):
                return c

def grow(adj,c):
    Q=set(range(len(adj)))
    U=set(c)
    k=len(c)
    extra=[]
    P={}
    factor=1
    for i,x in enumerate(c):
        for d in range(1,k-1):
            if 2*d<k or (2*d==k and i>=d):
                P[x,c[(i+d)%k]]=P[c[(i+d)%k],x]={c[(i+j)%k] for j in range(d+1)}
            else:
                extra.append((x,c[(i+1)%k],{c[(i+d+1)%k]}))
    while Q-U:
        x=min(z for z in Q-U if adj[z]&U)
        nb=adj[x]&U
        p=min(nb)
        if len(nb)==1:
            b=min(z for z in U-{p} if all(z not in P[p,y] for y in U-{p,z}))
            extra.extend((p,y,{x}) for y in sorted(U-{p,b}))
            extra.append((x,b,{p}))
            for y in U:
                P[x,y]=P[y,x]={x}|({p} if y==p else P[p,y])
        else:
            factor*=len(nb)-1
            extra.extend((p,y,{x}) for y in sorted(U-{p}))
            T=paths(adj,x,U|{x})
            for y in U:P[x,y]=P[y,x]=T[y][0]
        U.add(x)
    return [(x,y,Q-P[x,y]) for x,y in combinations(sorted(Q),2)]+extra,factor

def coords(n,rows):
    keep=[(a,b) for b in range(n) for a in range(n) if a!=b and a!=(b+1)%n]
    return [[(int(a==x)-int(a==y))*int(b in F) for a,b in keep] for x,y,F in rows]

def check(n):
    seen=assignments=completed=0
    for adj in graphs(n):
        c=cycle(adj)
        if not c and max(map(len,adj))<=2:continue
        seen+=1
        for rows in choices(adj):
            assert old["rank"](coords(n,rows))==len(rows)
            assignments+=1
        if c:
            rows,f=grow(adj,c)
            assert len(rows)==n*(n-2)
            assert abs(det(coords(n,rows)))==f
            completed+=1
    print(n,seen,assignments,completed,flush=True)

def example():
    adj=[{1,2,3},{0,2,3},{0,1},{0,1,4},{3}]
    rows,f=grow(adj,(0,1,2))
    assert f==abs(det(coords(5,rows)))==1
    fs=((1,3,0,2,1),(0,2,4,1,3))
    certs={"010110110":[13,11,12,10,8,0,1,3],
           "011010110":[12,14,8,10,11,0,1,3]}
    assert list(old["shortest"](5,fs))==[tuple(map(int,w)) for w in certs]
    for w,idx in certs.items():
        P,T=old["cuts"](5,fs,tuple(map(int,w)))
        assert len(set(idx))==len(w)-1
        assert [set(p) for p in P[-4:-1]]==[{0,1},{0,2},{0,4}]
        for i,j in enumerate(idx,1):
            x,y,F=rows[j]
            assert x in P[i] and y in P[i]
            assert {T[i][z] for z in F}.isdisjoint(T[i][z] for z in set(range(5))-F)
    print("both five-state certificates passed")

if __name__=="__main__":
    example()
    for n in range(3,6):check(n)
    for n in range(3,10):
        Q=set(range(n))
        adj=[Q-{x} for x in range(n)]
        rows,f=grow(adj,cycle(adj))
        assert abs(det(coords(n,rows)))==f
    print("complete graphs 3..9 passed")
