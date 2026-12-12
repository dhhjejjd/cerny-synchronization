"""Exact finite regression for the separated-axis proof. Standard library."""
from math import gcd
from itertools import permutations
from collections import deque

def bfs(n,fs,S,inverse=False):
    todo=deque([(S,'')])
    seen={S}
    while todo:
        A,w=todo.popleft()
        if (len(A)>len(S) if inverse else len(A)==1):
            return w[::-1] if inverse else w
        for j,f in enumerate(fs):
            B=(frozenset(i for i in range(n) if f[i] in A) if inverse else
               frozenset(f[i] for i in A))
            if B not in seen:
                todo.append((B,w+str(j)))
                seen.add(B)

def check(a,b,c):
    C=a*b*c
    H=a*c-a-c
    L=C+H+1
    while gcd(L,2*C)!=1: L+=1
    K=c*(a+b)-a-b-c
    s=a+b-1
    M=s*L+K
    w=[1]
    for step,size in [(a,c),(c,b),(b,L),(L,a)]:
        temp=[0]*(len(w)+(size-1)*step)
        for i in range(len(temp)):
            temp[i]=(w[i] if i<len(w) else 0)+(temp[i-step] if i>=step else 0)-(w[i-step*size] if i>=step*size and i-step*size<len(w) else 0)
        w=temp
    gaps=[i for i in range(H+1) if not w[i]]
    assert len(w)==M+1 and [i for i in range(M+1) if not w[i]]==gaps+[M-h for h in reversed(gaps)]
    residues=[(sign*h)%(a*c) for h in gaps for sign in (1,-1)]
    assert len(set(residues))==len(residues) and all(x%a and x%c for x in residues)
    # Polynomial B, checked via the exact product identity.
    B=[1,-1]+[0]*(a*b-2)
    for step in (a,b):
        for i in range(step,len(B)): B[i]+=B[i-step]
    assert B[a*b-s]==1 and not any(B[a*b-s+1:])
    # Direct recurrence for the impulse responses through index (s+1)L-1.
    for j in gaps+[M-h for h in gaps]:
        q=[0]*j+w[:M-j]+[0]*((s+1)*L-M)
        for step in (a,b,c,L):
            for i in range(len(q)-1,step-1,-1):q[i]-=q[i-step]
        for step in (a*c,c*b,b*L,L*a):
            for i in range(step,len(q)):q[i]+=q[i-step]
        assert q[M]==0 and q[:M]==[int(i==j) for i in range(M)]
        support={z%b for z in range(L) if q[s*L+z]!=q[s*L+z-C]}
        assert len(support)==b
    return 2*len(gaps)

if __name__=='__main__':
    fs=((0,0,1,3),(3,1,3,2))
    assert bfs(4,fs,frozenset(range(4)))=='0010100'
    assert bfs(4,fs,frozenset(range(3)),True)=='00101'
    print('reset 7, extension 5')
    cases=[x for triple in [(3,5,7),(3,5,11),(5,7,9),(5,7,11),(7,9,11),(3,7,25)]
           for x in permutations(triple) if x[0]<x[1]]
    print(len(cases),'orientations;',sum(check(*x) for x in cases),'impulses')

