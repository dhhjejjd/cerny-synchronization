"""Python 3.10+. Integer elimination for the upper test, bit ranks for the lower."""
from itertools import combinations
from math import comb,gcd

def basis(rows):
    piv={}
    for x in rows:
        while x:
            i=x.bit_length()-1
            if i not in piv:
                piv[i]=x
                break
            x^=piv[i]
    return len(piv)

def reduce_row(row,piv):
    for i,p in sorted(piv.items()):
        if row[i]:
            row=[p[i]*a-row[i]*b for a,b in zip(row,p)]
            z=gcd(*row)
            if z>1: row=[a//z for a in row]
    return row

def upper(n,levels,pull,weights,goal):
    # Certify one size at a time. The last success is not needed.
    done={2**n-1}
    count=reset=0
    for k in range(n-1,1,-1):
        live=set(levels[k])
        while live:
            ready={s for s in live if any(p[s] in done for p in pull)}
            piv={}
            for s in live-ready:
                x=reduce_row(weights[s],piv)
                if any(x):piv[next(i for i,y in enumerate(x) if y)]=x
                if len(piv)==n:break
            add={s for s in ready if any(reduce_row(weights[s],piv))}
            assert add
            count+=1
            done.update(add)
            live-=add
            if not reset and done&goal: reset=count+1
    assert 0<reset<=count+1<=(n-1)**2
    return reset,count

def check(d):
    n=4*d
    m=n//2
    R=(1<<m)-1
    f=[i//2 for i in range(n)]
    g=[(i+m)%n for i in range(n)]
    P=[]
    for a in (f,g):
        p=[0]*(1<<n)
        for x,y in enumerate(a):p[1<<y]|=1<<x
        for s in range(1,1<<n):
            bit=s&-s
            p[s]=p[s-bit]|p[bit]
        P.append(p)
    levels=[[] for _ in range(n+1)]
    W={}
    for s in range(1,2**n-1):
        k=s.bit_count()
        if k==1:continue
        levels[k].append(s)
        a=(s&R).bit_count()
        w=comb(a,k//2+1) if k<=m else comb(m-k+a,m-(k+1)//2+1)
        assert (w>0)==(P[0][s].bit_count()>k)
        W[s]=[n*((s>>i)&1)-k for i in range(n-1)]+[w]
    ranks=[]
    for k in range(2,m+1):
        # Rows encode every monomial through degree d in characteristic two.
        low,rest=[],[]
        for s in levels[k]:
            I=[i for i in range(n) if s>>i&1]
            row=0
            for j in range(min(k,d)+1):
                for J in combinations(I,j):row|=1<<sum(1<<i for i in J)
            (low if (s&R).bit_count()<=d else rest).append(row)
        r=basis(low)
        assert r==basis(low+rest)
        ranks.append(r)
    print(n,ranks,upper(n,levels,P,W,{P[0][1<<i] for i in range(m)}))

if __name__=='__main__':
    for d in (1,2,3,4):check(d)
    for d in range(1,101):
        n=4*d
        a=[x//2 for x in range(n)]
        b=[(x+2*d)%n for x in range(n)]
        U={0}
        image=set(range(n))
        for i in range((n-1).bit_length()):
            assert len(image)>1
            image={a[x] for x in image}
            U={a[x] for x in U}
            U|={b[x] for x in U}
        assert U==set(range(n)) and image=={0}
    print('100 reachability and reset checks')

