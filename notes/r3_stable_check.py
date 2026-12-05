"""Verify the numerical part of the two-copy return argument for eight states."""
from math import floor


def bound(n,j):
    a=8-j
    cost=n-2*j+3+2*a
    entry=2+2*a
    ordinary=entry+(j-1)**2*cost
    if j!=7:
        return ordinary
    # In the C7 case at most one state is moved by the idempotent.
    # Choose a fixed state with small fibre for the blockwise return map.
    cycle=min(cost, (n-1)//6+3)
    critical=entry+30*cycle+6*cost
    return min(ordinary, max(entry+32*cost,critical))


if __name__=='__main__':
    for j in range(1,8):
        margins=[((n-1)**2-bound(n,j),n) for n in range(23,44)]
        print(j,min(margins))
        assert min(margins)[0]>=0
