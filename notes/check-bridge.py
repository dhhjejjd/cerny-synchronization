"""Exact tests for the quotient cone bound. Python 3.10+."""
from collections import Counter, deque
from itertools import product

def family(m,k):
    n=2*m+k
    z=2*m
    f,g,a,b=[list(range(n)) for _ in range(4)]
    g[:z]=list(range(1,z))+[0]
    b[z:]=list(range(z+1,n))+[z]
    f[0],f[m],f[1],f[m+1]=m+1,1,0,0
    f[2],f[z]=z,2
    a[0],a[m],a[z],a[z+1]=z+1,z,0,0
    return f,g,a,b

def edge(n,x,y):
    return [int(i==x)-int(i==y) for i in range(n)]

def push(f,v):
    out=[0]*len(v)
    for x,y in enumerate(f): out[y]+=v[x]
    return out

def imbalance(f):
    c=Counter(f)
    return [c[i]-1 for i in range(len(f))]

def rank(rows):
    piv={}
    for row in rows:
        for j in range(len(row)):
            x=row[j]
            if not x: continue
            if j not in piv:
                piv[j]=row
                break
            base=piv[j]
            row=[base[j]*y-x*z for y,z in zip(row,base)]
    return len(piv)

def test(m,k):
    n=2*m+k
    z=2*m
    A=family(m,k)
    f,g,a,b=A
    h=edge(n,0,m)
    assert imbalance(f)==imbalance(a)==h
    assert not any(imbalance(g)+imbalance(b))
    u=push(g,h)
    assert push(f,h)==[-x for x in u]
    v=push(a,h)
    assert v==edge(n,z+1,z)
    W=[h,u]
    for j in range(k):
        assert v==edge(n,z+(j+1)%k,z+j)
        W.append(v)
        v=push(b,v)
    assert rank(W)==k+1
    assert rank([h]+[push(T,h) for T in A])==3
    D={0:0}
    q=deque([0])
    while q:
        x=q.popleft()
        for T in A:
            y=T[x]
            if y not in D:
                q.append(y)
                D[y]=D[x]+1
    assert D[m]==m and len(D)==n
    V=[h]
    for j in range(m-1): V.append(push(g,V[-1]))
    v=push(f,V[2])
    for j in range(m):
        V.append(v)
        v=push(g,v)
    assert rank(V+W)==n-1
    if n<=16:
        full=2**n-1
        pre=[[] for _ in range(full+1)]
        for T in A:
            single=[0]*n
            for i,x in enumerate(T): single[x]|=1<<i
            pull=[0]*(full+1)
            for s in range(1,full):
                bit=s&-s
                pull[s]=pull[s-bit]|single[bit.bit_length()-1]
                pre[pull[s]].append(s)
        def bfs(targets):
            dist=dict.fromkeys(targets,0)
            todo=deque(dist)
            while todo:
                y=todo.popleft()
                for x in pre[y]:
                    if x not in dist:
                        dist[x]=dist[y]+1
                        todo.append(x)
            return dist
        groups=[[] for _ in range(n+1)]
        for x in range(full+1): groups[x.bit_count()].append(x)
        levels=[]
        seeds=[full]
        for j in range(n-1,0,-1):
            dist=bfs(seeds)
            if j==1: assert dist[1<<m]==m+1
            levels.append(max(dist[x] for x in groups[j]))
            seeds.extend(groups[j])
        reset=bfs([full])
        rt=min(reset[x] for x in groups[1])
        assert max(levels)<=n-1 and rt<=1+(n-2)*(n-1)
        print(m,k,n,max(levels),rt)

if __name__=='__main__':
    for m in range(4,25):
        for k in range(3,m): test(m,k)
    print('231 family members')
