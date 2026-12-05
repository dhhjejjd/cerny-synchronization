"""(9,14) rank-eight crossing product: independent integer recurrence."""
from math import comb


def run():
    x=[0]*10
    either=[0]*10
    for j in range(2,10):
        direct=comb(11-j,2)+comb(16-j,2)-5
        # Local full macro cap 8; two-step crossing product has rank eight.
        local=2 if j==9 else min(8*comb(11-j,2),2+8*(comb(11-j,2)-1))
        x[j]=min(direct+either[j-1],local+x[j-1])
        either[j]=min(direct+either[j-1],1+x[j])
        print(j,direct,x[j],either[j])
    print('total',2+x[9])
    assert 2+x[9]<=484

if __name__=='__main__':
    run()
