"""Exact finite checks for periodic.md. Standard library only."""
from itertools import product
from collections import deque

def budget(n,m,d):
    return 1+(n-2)*m+(n//d-1)*(2*n-2-m)

for n in range(2,501):
    for m in range(2,n):
        if n%m: continue
        for d in range(2,m+1):
            if m%d==0 and (d>=3 or m==2):
                assert budget(n,m,d)<=(n-1)**2

# All folded target counts with two copies per residue.
# h = delta_0 - delta_(m/p) detects exactly the top prime power.
for m,p in [(2,2),(4,2),(8,2),(3,3),(9,3),(5,5)]:
    for c in product(range(3),repeat=m):
        if sum(c)%p:
            assert any(c[i]>c[i-m//p] for i in range(m))
        # delta_0 - delta_1 detects every order > 1, hence D=m
        if sum(c)%m:
            assert any(c[i]>c[i-1] for i in range(m))

n=18
letters=[[(-i)%n for i in range(n)],[(1-i)%n for i in range(n)],
         [i-3 if i%9==3 else i for i in range(n)],
         [1-i if i<2 else i for i in range(n)]]
h=[letters[2].count(i)-1 for i in range(n)]
assert h==[1,0,0,-1,0,0,0,0,0]*2
assert budget(18,9,3)==270
# Forward subset BFS with path reconstruction.
full=frozenset(range(n))
queue=deque([full])
paths={full:""}
while queue:
    s=queue.popleft()
    if len(s)==1: break
    for j,f in enumerate(letters):
        t=frozenset(f[i] for i in s)
        if t not in paths:
            paths[t]=paths[s]+str(j)
            queue.append(t)
assert len(s)==1 and len(paths[s])<=270
def run(i):
    for j in paths[s]:
        i=letters[int(j)][i]
    return i
assert {run(i) for i in full}==s
print("Checks passed. Degree 18 threshold:",len(paths[s]),"word:",paths[s])
