"""Two-block budgets via unions of cheap pairs; arbitrary pair witnesses allowed."""
from math import comb
from r4_nine import collisions


def bound(h, x, y, t=9):
    inside = [0]*10
    any_block = [0]*10
    for j in range(2,10):
        both = comb(11-j,2) + comb(16-j,2)
        raw = min(both-4, both+h-min(x,10-j)-min(y,15-j))
        cj = comb(11-j,2)
        local = min(8*cj, 2+8*(cj-collisions(9,t)) if j<=t else 2)
        strategies = [raw+any_block[j-1],local+inside[j-1]]
        for i in range(1,j):
            d = 9-i
            steps=64 if i==1 else d*d if d<=3 else comb(d+2,3)-1
            strategies.append(steps*8+inside[i])
        inside[j] = min(strategies)
        any_block[j] = min(raw+any_block[j-1],1+inside[j])
    return 2+inside[9]


if __name__=='__main__':
    for h in range(1,9):
        values = [(y,bound(h,0,y)) for y in range(5,92) if bound(h,0,y)<=484]
        print(h,'first Y-only cutoff:',next(iter(values),None))
