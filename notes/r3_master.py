"""Certified arithmetic for two-copy bounds; no automata sampling here."""
from math import comb
from r3_a import budget, collisions
from r3_stable_check import bound as stable_bound
from block_budgets import profiles


def short_singular(n, j, length):
    # X -> Y embeds X; Y -> X is onto. The target is Xw (no iteration).
    entry=2+length
    cost=n-2*j+3+length
    result=entry+(j-1)**2*cost
    if j==7:
        cycle=min(cost,(n-1)//6+1+length)
        result=min(result,entry+max(32*cost,6*cost+30*cycle))
    return result


def parameters():
    cases=0
    for k in range(8,15):
        for m in range(k-4,k-1):
            for n in range(m*k,k*k-3*k+4):
                big=n-(m-1)*k
                bound=(m-1)**2+(m-1)*comb(k+1,3)+comb(big+1,3)
                assert bound <= (n-1)**2
                cases+=1
    return cases


if __name__=='__main__':
    print('parameter endpoint checks:',parameters())
    print('s old_excess new_signed_excess required_macro_L certified_short_loop')
    for s in range(15,36):
        n=s+8; square=(n-1)**2
        assert all(stable_bound(n,j)<=square for j in range(1,8))
        pairs=collisions(s,8)
        old=budget(s,8,pairs)
        new=budget(s,8,pairs,library_cap=s-5)
        # Remaining cases force every shortest singular return past this length.
        short=max(e for e in range(1,40)
                  if max(short_singular(n,j,e) for j in range(1,8))<=square)
        print(s,old-square,new-square,(square-2)//(s-5)+1,short)
