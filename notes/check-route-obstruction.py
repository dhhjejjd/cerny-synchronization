"""Exact checks for route-obstruction.md. Run with Python 3 without -O."""
from itertools import combinations,product
import runpy
from pathlib import Path
lib=runpy.run_path(str(Path(__file__).with_name("check-graph-basis.py")))
old=lib["old"]

def small():
    Q=set(range(4))
    pairs=list(combinations(range(4),2))
    slots=[(x,y,frozenset(F)) for x,y in pairs for F in
           [Q-{x,y}]+[{z} for z in sorted(Q-{x,y})]]
    candidates=set()
    for adj in lib["graphs"](4):
        if not lib["cycle"](adj) and max(map(len,adj))<=2:continue
        for rows in lib["choices"](adj):
            base={slots.index((x,y,F)) for x,y,F in rows}
            for i,j in combinations([k for k,s in enumerate(slots) if len(s[2])==1 and k not in base],2):
                B=tuple(sorted(base|{i,j}))
                if lib["det"](lib["coords"](4,[slots[k] for k in B])):
                    candidates.add(sum(1<<k for k in B))
    print("bases",len(candidates))
    def check(opts):
        for B in candidates:
            if not all(B&t for t in opts):continue
            def assign(j,free):
                if j==len(opts):return True
                avail=opts[j]&free
                while avail:
                    bit=avail&-avail
                    if assign(j+1,free^bit):return True
                    avail-=bit
                return False
            if assign(0,B):return True
        return False
    from functools import lru_cache
    check=lru_cache(None)(check)
    total=miss=bad=0
    for fs in combinations(product(range(4),repeat=4),2):
        good=sync=False
        for w in old["shortest"](4,fs):
            total+=1
            sync=True
            P,T=old["cuts"](4,fs,w)
            opts=[]
            for p,t in zip(P[1:-1],T[1:-1]):
                opts.append(sum(1<<k for k,(x,y,F) in enumerate(slots)
                    if x in p and y in p and {t[z] for z in F}.isdisjoint(t[z] for z in Q-F)))
            if check(tuple(sorted(opts,key=int.bit_count))):good=True
            else:
                if not miss:print("miss",fs,w)
                miss+=1
        if sync and not good:
            if not bad:print("bad",fs)
            bad+=1
    print(total,miss,bad)

def example(n):
    Q=set(range(n))
    clones=[0]+list(range(5,n))
    a=list(range(n))
    a[1:5]=[2,4,1,3]
    for x,y in zip(clones,clones[1:]+[0]):a[x]=y
    b=[4,3,0,4,3]+[4]*(n-5)
    fs=(a,b)
    w=(1,1,0,0,1,1)
    assert list(old["shortest"](n,fs))==[w]
    for x in Q:
        seen={x}
        todo=[x]
        for z in todo:
            for f in fs:
                if f[z] not in seen:
                    seen.add(f[z])
                    todo.append(f[z])
        assert seen==Q
    P,T=old["cuts"](n,fs,w)
    forced={(3,4):{1,3,4},(1,3):{1,2,3},(1,2):{1,2,4}}
    for i,(e,B) in enumerate(forced.items(),2):
        assert set(P[i])==set(e)
        assert len(set(T[i]))==2 and len(Q-B)>=2
        assert {z for z in Q if T[i][z]==T[i][e[0]]}==B
    cert=[(0,4,{2})]+[(x,y,Q-B) for (x,y),B in forced.items()]+[(0,3,{2})]
    for i,(x,y,F) in enumerate(cert,1):
        assert x in P[i] and y in P[i]
        assert {T[i][z] for z in F}.isdisjoint(T[i][z] for z in Q-F)
    rows=[(x,y,Q-forced.get((x,y),{x,y})) for x,y in combinations(range(n),2)]
    rows.extend([cert[0],cert[-1]])
    assert old["rank"](lib["coords"](n,rows))==len(rows)
    if n==5:
        bits=[sum((1<<(5*x+z))|(1<<(5*y+z)) for z in F) for x,y,F in rows]
        assert runpy.run_path(str(Path(__file__).with_name("check-arc-basis.py")))["rank"](bits)==12
        total=0
        for adj in lib["graphs"](5):
            total+=1
            assert not all(y in adj[mid] and x in adj[mid] and y not in adj[x]
                           for (x,y),B in forced.items() for mid in B-{x,y})
        print("connected graphs excluded",total)

if __name__=="__main__":
    small()
    for n in range(5,21):example(n)
    print("obstruction and repair 5..20 passed")
