"""Check the quotient schedule and the two exact costs. Python 3.10+."""
from collections import deque


def quotient(k):
    s=2*k+1
    preserve=list(range(s))
    b=preserve.copy()
    c=preserve.copy()
    b[0]=k
    c[k]=0
    return [preserve[1:]+[0],b,c]


def schedule(k):
    # Inverse time. b grows toward the negative end, c toward positive.
    # After t inverse rotations adding t to labels puts active edge at t.
    events=[(0,1)]
    events.extend((i*k,2) for i in range(1,k+1))
    events.extend((i*(k+1),1) for i in range(1,k))
    prev=0
    word=[]
    for t,j in sorted(events):
        word+=[0]*(t-prev)+[j]
        prev=t
    return word[::-1]


def bfs(m,letters):
    full=(1<<m)-1
    q=deque([full])
    D={full:0}
    while q:
        x=q.popleft()
        if x.bit_count()==1:
            return D[x]
        for f in letters:
            y=sum({1<<f[i] for i in range(m) if x>>i&1})
            if y not in D:
                D[y]=D[x]+1
                q.append(y)
    return None


def verify(k,p,H):
    s=2*k+1
    m=s*p
    n=m+H
    q=quotient(k)
    row=[i//p for i in range(m)]+[1]*H
    a=[p*(i//p)+(i+1)%p for i in range(m)]
    a+=[p if j==0 else m+j-1 for j in range(H)]
    reps=[i*p for i in range(s)]
    if H:
        reps[1]=n-1
    letters=[[reps[f[j]] for j in row] for f in q]
    assert all(row[a[x]]==row[x] for x in range(n))
    for f,g in zip(letters,q):
        assert all(row[f[x]]==g[row[x]] for x in range(n))
        assert H==0 or n-1 in f[:m]
    word=schedule(k)
    assert len(word)==k*k+2*k
    S=set(range(n))
    for j in word:
        S={letters[j][x] for x in S}
    assert len(S)==1
    if k<=5:
        assert bfs(s,q)==len(word)
    if k<=3 and p==2 and H==s:
        assert bfs(n,letters+[a])==len(word)
    if p==2 and H==s and k>=16:
        assert (H+1)*len(word)>(n-1)**2
    bound=s*(s-1)+H+(p-1)*(n+H-1)
    assert len(word)<=bound<=(n-1)**2


def no_padded_collision(p):
    # A transient above X_1. Letters b,c send both rows to X,Y.
    T=2*p
    a=[i//p*p+(i+1)%p for i in range(T)]+[1]
    b=[i%p for i in range(T)]+[1]
    b[0]=T
    c=[p+i%p for i in range(T)]+[p]
    for f in (b,c):
        for row in (0,p):
            assert len({a[f[i]] for i in range(row,row+p)})==p
    assert len({a[b[b[i]]] for i in range(p)})==p-1
    assert bfs(T+1,[a,b,c])<=(T)**2


def unequal():
    from itertools import product
    count=0
    # B={0,1,2}, cycle {0,1}, and the other block {3,4}.
    a=[1,0,0,4,3]
    v=a
    # One letter takes all states to B. The other swaps the blocks.
    for f in product(range(3),repeat=5):
        for g in product((3,4), (3,4), (3,4), range(3), range(3)):
            letters=[a,f,g]
            start=frozenset((0,1))
            Q=[start]
            paths={start:[]}
            witness=None
            for S in Q:
                if S<=set(range(3)) and len({v[i] for i in S})==1:
                    witness=paths[S]
                    break
                for h in letters:
                    T=frozenset(h[i] for i in S)
                    if T not in paths:
                        paths[T]=paths[S]+[h]
                        Q.append(T)
            distance=bfs(5,letters)
            assert (witness is None)==(distance is None)
            if witness is None:
                continue
            assert len(witness)<=4
            S=set(range(5))
            for h in [f,v]+witness+[v]:
                S={h[i] for i in S}
            assert len(S)==1
            count+=1
    assert count==17232
    print('Small synchronizing cases:',count)


if __name__=='__main__':
    unequal()
    for p in (2,3,5,7,11):
        no_padded_collision(p)
    for k in range(2,51):
        for p in (2,3,5):
            for H in (0,2*k+1):
                verify(k,p,H)
    for k in (16,20,50):
        s=2*k+1
        print('n, exact, square, padded:',3*s,k*k+2*k,(3*s-1)**2,(s+1)*(k*k+2*k))
