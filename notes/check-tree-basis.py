"""Tree completions, signed determinants and a branching prefix example."""
from pathlib import Path
from itertools import permutations, product
import runpy
here=Path(__file__).parent
arc=runpy.run_path(str(here/"check-arc-basis.py"))
old=runpy.run_path(str(here/"check-shortest-cuts.py"))
rank=arc["rank"]

def tree(n,code):
    adj=[set() for _ in range(n)]
    deg=[1+code.count(x) for x in range(n)]
    for y in code:
        x=deg.index(1)
        adj[x].add(y)
        adj[y].add(x)
        deg[x]-=1
        deg[y]-=1
    x,y=[v for v in range(n) if deg[v]]
    adj[x].add(y)
    adj[y].add(x)
    return adj

def build(adj):
    n=len(adj)
    Q=set(range(n))
    o=next(x for x in Q if len(adj[x])>=3)
    a,b,c=sorted(adj[o])[:3]
    U={o,a,b,c}
    extra=[(a,b,{o}),(a,c,{o})]
    while U!=Q:
        x=min(v for v in Q-U if adj[v]&U)
        p,=adj[x]&U
        omit=min(y for y in U-{p} if len(adj[y]&U)==1)
        extra.extend((p,y,{x}) for y in sorted(U-{p,omit}))
        extra.append((x,omit,{p}))
        U.add(x)
    rows=[]
    for x in range(n):
        paths={x:{x}}
        todo=[x]
        for z in todo:
            for y in adj[z]-paths.keys():
                paths[y]=paths[z]|{y}
                todo.append(y)
        for y in range(x+1,n):rows.append((x,y,Q-paths[y]))
    return rows+extra

def check(adj,integer):
    n=len(adj)
    rows=build(adj)
    assert len(rows)==n*(n-2)
    bits=[]
    for x,y,F in rows:
        assert x not in F and y not in F and F
        v=sum(1<<b for b in F)
        bits.append((v<<(x*n))^(v<<(y*n)))
    assert rank(bits)==len(rows)-1
    assert rank(bits[:n*(n-1)//2])==n*(n-1)//2-1
    odd=[x for x in range(n) if len(adj[x])%2]
    relation=0
    for (x,y,F),v in zip(rows[:n*(n-1)//2],bits):
        if x in odd and y in odd:relation^=v
    assert len(odd)>=2 and not relation
    if integer:
        coord=[(a,b) for b in range(n) for a in range(n)
               if a!=b and a!=(b+1)%n]
        mat=[[(int(a==x)-int(a==y))*int(b in F) for a,b in coord]
             for x,y,F in rows]
        assert abs(arc["determinant"](mat))==2

def star_word(n):
    m=n-1
    fs=((0,)+(1,)*m,(0,)+tuple(range(2,n))+(1,),tuple(range(m))+(0,))
    w=(0,)+(1,)*(m-1)+(2,)
    P,T=old["cuts"](n,fs,w)
    adj=tree(n,(0,)*(n-2))
    rows=build(adj)
    for i in range(1,n):
        assert set(P[i])=={0,i}
        assert {x for x in range(n) if T[i][x]==T[i][0]}=={0,i}
        assert (0,i,set(range(n))-{0,i}) in rows
    if n<=11:assert len(next(old["shortest"](n,fs)))==n

def example():
    fs=((2,0,1,3,2),(0,4,3,2,1))
    w=(0,1,0,0,1,0,0,1,0)
    assert list(old["shortest"](5,fs))==[w]
    P,T=old["cuts"](5,fs,w)
    rows=build(tree(5,(1,1,0)))
    cert=[(0,1,{4}),(0,2,{1}),(2,3,{0,4}),(0,3,{2,4}),
          (2,4,{3}),(1,2,{0,3,4}),(0,1,{2,3,4}),(0,4,{1,2,3})]
    assert len({rows.index(r) for r in cert})==len(w)-1
    for i,(x,y,F) in enumerate(cert,1):
        assert x in P[i] and y in P[i]
        assert {T[i][z] for z in F}.isdisjoint(T[i][z] for z in set(range(5))-F)
    for p in permutations(range(5)):
        assert any(sum(p[j] in s and p[j-1] not in s for j in range(5))>1
                   for s in P[1:-1])
    print("five-state certificate passed")

if __name__=="__main__":
    example()
    for n in range(4,8):
        count=0
        for code in product(range(n),repeat=n-2):
            if len(set(code))==len(code):continue
            check(tree(n,code),n<=6)
            count+=1
        print(n,count,flush=True)
    for n in range(4,31):star_word(n)
    print("star words 4..30, BFS 4..11")
