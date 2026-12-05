from itertools import permutations,product
from r4_slack import solve
from r3_e import shortest
fs=((1,3,2,0,0),(4,1,3,0,2)),((3,4,2,1,0,0),(3,3,0,2,5,0))
for maps in fs:
 n=len(maps[0]);Q=range(n)
 eq=[p for p in product(Q,repeat=n) if p[0]==0 and all(p[i]<=1+max(p[:i]) for i in range(1,n)) and all(p[i]!=p[j] or p[f[i]]==p[f[j]] for i in Q for j in Q for f in maps)]
 orb={tuple(sorted(tuple(p[f[p.index(i)]] for i in Q) for f in maps)) for p in permutations(Q)}
 print(n,'congruences',eq,'orbit',len(orb),'optimum',shortest(maps,frozenset(Q)), 'slack1',solve(maps,1))
