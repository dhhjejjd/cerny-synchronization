"""Comparison only where the block deletion theorem's action hypotheses hold."""
from block_budgets import bounds, profiles

for k in (9,10):
    for m in range(2,k-4):
        seen=0
        bad=[]
        for n in range(m*k,k*k-3*k+4):
            for tail in profiles(n-k,m-1,k):
                sizes=(k,)+tail
                seen+=1
                deleted=(m-1)**2+1+(n-k-1)**2+2**k-k-1
                excess=min(bounds(sizes),deleted)-(n-1)**2
                if excess>0:
                    bad.append((sizes,excess))
        print(k,m,'checked',seen,'shortfalls',bad)
