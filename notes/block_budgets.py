"""All exceptional block-size profiles for fixed minimum block k<=7.
The tail discount applies at every original-machine stage (return-kernel-proof.txt).
Combinations outside the finite loop satisfy the full macro bound analytically.
"""
from math import comb


def profiles(total, count, floor):
    if count == 1:
        if total >= floor:
            yield (total,)
        return
    for s in range(floor, total // count + 1):
        for rest in profiles(total-s, count-1, s):
            yield (s,)+rest


def bounds(sizes):
    k, m, n = sizes[0], len(sizes), sum(sizes)
    quotient = (m-1)**2
    entry = quotient+m-1
    macro = n-k+1
    results = [quotient+sum(comb(s+1,3) for s in sizes),
               entry+macro*(k-1)**2]
    # In each s-state block, a return into k states merges at least this
    # many pairs, attained by distributing the s points evenly.
    kernels = sum(k*comb(s//k,2)+(s%k)*(s//k) for s in sizes)
    inside=[0]*(k+1)
    anywhere=[0]*(k+1)
    def target_cost(h):
        prefix=max(m-1,n-k-h*(m-1)+1)
        return min(macro,prefix+m-1)
    def full_steps(h):
        loss=k-h
        if h==1:
            return (k-1)**2
        return loss**2 if loss<=3 else comb(loss+2,3)
    for rank in range(2,k+1):
        direct=sum(comb(s-rank+2,2) for s in sizes)-max(0,kernels-(m-1))
        local=comb(k-rank+2,2)*target_cost(rank-1)
        inside[rank]=min(direct+anywhere[rank-1],local+inside[rank-1],
                         *(full_steps(h)*target_cost(h)+inside[h]
                           for h in range(1,rank)))
        anywhere[rank]=min(direct+anywhere[rank-1],m-1+inside[rank])
    results.append(entry+inside[k])
    if k==7:
        # Table 1 of de Bondt, Don and Zantema: threshold <=32 or basic C7.
        # In C7 even rank <=5 already needs both nonidentity actions.
        results.append(entry+max(32*macro,36*target_cost(5)))
    return min(results)


if __name__ == '__main__':
    for k in range(4,8):
        B=(k-1)**2
        failures=[]
        checked=0
        # t>=B+1 is covered even with the coarser macro n+m-2.
        # Since t>=m(k-1), these are all remaining m and t.
        for m in range(2,B//(k-1)+1):
            for t in range(m*(k-1),B+1):
                n=m+t
                for rest in profiles(n-k,m-1,k):
                    sizes=(k,)+rest
                    checked+=1
                    if bounds(sizes)>(n-1)**2:
                        failures.append(sizes)
        print('k',k,'checked',checked,'uncovered profiles',failures)
