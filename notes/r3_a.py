"""Eight-point target, two blocks. Certified cost using the actual return map."""
from math import comb
from block_budgets import profiles, bounds


def budget(s, image_rank, kernel_pairs, extra_entry=2, library_cap=None):
    # A one-letter X -> Y route followed by Y -> X gives an X-macro
    # of rank <= image_rank and cost at most 2.
    k=8
    n=s+k
    caps=[0]+[min(n-k+1,max(1,n-k-h+1)+1) for h in range(1,k)]
    if library_cap is not None:
        caps=[min(c,library_cap) for c in caps]
    inside=[0]*(k+1)
    anywhere=[0]*(k+1)
    for j in range(2,k+1):
        old=comb(k-j+2,2)+comb(s-j+2,2)
        # If there are fewer than j fibres, no large-block long prefix can occur.
        new=1+comb(k-j+2,2)
        if image_rank>=j:
            new+=comb(s-j+2,2)-kernel_pairs
        raw=min(old,new)
        choices=[raw+anywhere[j-1],comb(k-j+2,2)*caps[j-1]+inside[j-1]]
        if image_rank<j:
            choices.append(2+inside[image_rank])
        for h in range(1,j):
            loss=k-h
            full=(49 if h==1 else loss**2 if loss<=3 else comb(loss+2,3)-1)
            # Pin's bound to deficiency 3 costs 9 instead of 10; then
            # Frankl--Pin applies to the subsequent specified images.
            choices.append(full*caps[h]+inside[h])
        inside[j]=min(choices)
        anywhere[j]=min(raw+anywhere[j-1],1+inside[j])
    # Reset the 2-state quotient into the large block (<=2), then return
    # to X in one more letter. Actual rank J may be below image_rank.
    low=max(3+(n-j+4)*(j-1)**2 for j in range(1,image_rank+1))
    return min(extra_entry+inside[k],1+comb(k+1,3)+comb(s+1,3),low)


def collisions(s,r):
    q,a=divmod(s,r)
    return r*comb(q,2)+a*q


if __name__=='__main__':
    count=0
    for m in (2,3):
        for n in range(8*m,44):
            for rest in profiles(n-8,m-1,8):
                count+=1
                prof=(8,)+rest
                gap=bounds(prof)-(n-1)**2
                if gap<=0: continue
                s=rest[0]
                sq=(n-1)**2
                ranks=[r for r in range(1,9) if budget(s,r,collisions(s,r))>sq]
                # Additional pairs, beyond the balanced surjection, sufficient
                # to close the budget. None means not enough even at maximal K.
                baseline=collisions(s,8)
                min_extra=next((i for i in range(comb(s-7,2)-baseline+1)
                                if budget(s,8,baseline+i)<=sq),None)
                print(prof,'old',gap,'new',max(0,budget(s,8,baseline)-sq),
                      'uncovered return ranks',ranks,'extra pairs',min_extra)
    print('profiles',count)
