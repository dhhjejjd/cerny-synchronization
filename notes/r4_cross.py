"""Two-block budgets, using both specified cross-letter ranks and kernel sizes."""
from math import comb
from r4_nine import collisions


def bound(k,s,f,g,product_rank=None,short_return=None,kernel_sizes=None):
    n=k+s
    kernels=(collisions(k,f),collisions(s,g)) if kernel_sizes is None else kernel_sizes
    cap=min(s+1,n-f-g+3)
    def cost(h):
        return min(cap,s-h+2)
    inside=[0]*(k+1)
    any_block=[0]*(k+1)
    for j in range(2,k+1):
        raw_old=sum(comb(b-j+2,2) for b in (k,s))
        raw=min(raw_old,1+sum(comb(b-j+2,2)-K for b,r,K in zip((k,s),(f,g),kernels) if r>=j))
        ordinary=comb(k-j+2,2)*cost(j-1)
        ret_rank=min(f,g) if product_rank is None else product_rank
        price,rank=(2,ret_rank) if short_return is None else short_return
        # Adjoin the particular two-letter return to each rank-targeted library.
        # On the small block, before reaching one of its kernel pairs all the
        # witness sets are transversals. The final cheap merge costs at most 2.
        local=min(ordinary,price+(comb(k-j+2,2)-collisions(k,rank))*cost(j-1)
                  if j<=rank else price)
        choices=[raw+any_block[j-1],local+inside[j-1]]
        if ret_rank<j:
            choices.append(2+inside[ret_rank])
        if rank<j:
            choices.append(price+inside[rank])
        for h in range(1,j):
            loss=k-h
            steps=(k-1)**2 if h==1 else loss**2 if loss<=3 else comb(loss+2,3)-1
            choices.append(steps*cost(h)+inside[h])
        inside[j]=min(choices)
        any_block[j]=min(raw+any_block[j-1],1+inside[j])
    # Include previous full-image choices. A two-step crossing starting in
    # either block gives a rank <= min(f,g) prefix after quotient entry.
    return min(2+inside[k],1+comb(k+1,3)+comb(s+1,3),
               2+(s-1)**2+2**k-k-1,
               max(4+(n-j+5)*(j-1)**2 for j in range(1,min(f,g)+1)))


if __name__=='__main__':
    for s in range(14,25):
        bad=[(f,g) for f in range(1,10) for g in range(1,10) if bound(9,s,f,g)>(s+8)**2]
        print(s,'unexcluded (X->Y rank, Y->X rank)',bad)
    for kernel in range(5,9):
        print('s=14, both full rank, Y kernel pairs',kernel,'excess for product ranks 8,9',
              [bound(9,14,9,9,r,kernel_sizes=(0,kernel))-484 for r in (8,9)])
