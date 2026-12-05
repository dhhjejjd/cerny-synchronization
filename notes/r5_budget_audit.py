"""Independent scalar checks of the (9,14) orbit and endpoint arguments."""
from math import comb
from itertools import combinations_with_replacement


def rank_budget(pair_diameter):
    inside=[0]*10
    anywhere=[0]*10
    for r in range(2,10):
        raw=comb(11-r,2)+comb(16-r,2)-4
        if r==2:
            raw=min(raw,pair_diameter)
        candidates=[raw+anywhere[r-1],8*comb(11-r,2)+inside[r-1]]
        for h in range(1,r):
            loss=9-h
            t=64 if h==1 else loss**2 if loss<=3 else comb(loss+2,3)-1
            candidates.append(8*t+inside[h])
        inside[r]=min(candidates)
        anywhere[r]=min(raw+anywhere[r-1],1+inside[r])
    return 2+inside[9]


if __name__=='__main__':
    assert rank_budget(123)==497 and rank_budget(109)<=484
    print('pair diameter 123,109:',rank_budget(123),rank_budget(109))
    for D in (38,40,41):
        fee,ell,i=max((2+i+min(3*(ell-i),(i-1)*(D+2)+2),ell,i)
                      for ell in range(1,170) for i in range(1,ell+1))
        print('D, maximum, attaining l,i:',D,fee,ell,i)
        assert (fee<=484)==(D<=40)
    print('2-regular orbit, high ranks:',2+125+123+102+83)
