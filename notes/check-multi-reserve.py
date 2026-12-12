"""Run from repository root with Python 3, without -O."""
from pathlib import Path
import runpy,random
from itertools import combinations,islice
lib=runpy.run_path(str(Path(__file__).with_name('check-row-reserve.py')))
rank,distances,cuts,shortest=[lib[k] for k in ('rank','distances','cuts','shortest')]

def data(n,fs,w,d):
    P,T=cuts(n,fs,w)
    groups=[]
    tight=[]
    for i in range(1,len(w)):
        S=sorted(set(P[i]))
        t=T[i]
        B=[sum(1<<z for z in range(n) if t[z]==a)
           for a in sorted(set(t)-{t[S[0]]})]
        p=next((e for e in combinations(S,2) if d[e]==len(w)-i),None)
        if p is None:
            groups.append([(a<<(n*x)) | (a<<(n*S[0])) for a in B for x in S[1:]])
        else:
            x,y=p
            tight.append((sum(B)<<(n*x)) | (sum(B)<<(n*y)))
    assert rank(tight)==len(tight)
    return tight,groups

def check_bound(n,fs,w,d):
    P,T=cuts(n,fs,w)
    M,G=data(n,fs,w,d)
    if len(G)<2:return False
    edges=[]
    for i in range(len(G)+1,len(w)):
        edges.append(next(e for e in combinations(sorted(set(P[i])),2)
                          if d[e]==len(w)-i))
    all_cols=M+sum(G,[])
    # Add all generators of the tight spaces too, not just the fixed list.
    for i in range(len(G)+1,len(w)):
        t=T[i]
        S=sorted(set(P[i]))
        for a in set(t)-{t[S[0]]}:
            f=sum(1<<z for z in range(n) if t[z]==a)
            all_cols.extend((f<<(n*x))^(f<<(n*S[0])) for x in S[1:])
    dim=rank(all_cols)
    for j in range(1,len(G)+1):
        X=set(P[j])
        loss=lib["local_loss"](n,edges,M,X)
        rows=[]
        for i in range(1,len(G)+1):
            t=T[i]
            weight=len(X&set(P[i]))-1
            if weight<=0:continue
            for a in set(t)-{t[x] for x in X}:
                rows.append((weight,sum(1<<z for z in range(n) if t[z]==a)))
        total=sum(rank(v for wgt,v in rows if wgt>=k) for k in range(1,len(X)))
        assert dim>=len(M)+max(0,total-loss)
    return True

def verify_witness(M,G):
    # Singleton lists force exactly the prescribed tight representatives.
    lib["lib"]["representatives"]([[v] for v in M]+G)

def test(M,G,depth=2,complements=False):
    m=len(M)
    q=[rank(M+g)-m for g in G]
    pairs={}
    triples={}
    for p in range(1,len(G)+1):
        U={i for i,a in enumerate(q) if a<p}
        if len(U)<p:continue
        if p==1:return p
        adj={i:set() for i in U}
        for i,j in combinations(sorted(U),2):
            if (i,j) not in pairs:pairs[i,j]=rank(M+G[i]+G[j])-m
            if pairs[i,j]<p:
                adj[i].add(j)
                adj[j].add(i)
        while U:
            V={i for i in U if len(adj[i]&U)>=p-1}
            if V==U:
                if depth==2 or p==2:return p
                discard=[]
                for i in U:
                    for j in adj[i]&U:
                        if i>=j:continue
                        common=adj[i]&adj[j]&U
                        count=0
                        for k in common:
                            h=tuple(sorted((i,j,k)))
                            if h not in triples:
                                triples[h]=rank(M+G[i]+G[j]+G[k])-m
                            if triples[h]<p:count+=1
                        if count<p-2:discard.append((i,j))
                if not discard:
                    if complements and len(U)-p<=1:
                        if all(rank(M+sum((G[i] for i in J),[]))-m>=p
                               for J in combinations(U,p)):
                            break
                    return p
                for i,j in discard:
                    adj[i].remove(j)
                    adj[j].remove(i)
            U=V
    return 0

def classical():
    n=13
    fs=(tuple(range(1,n))+(0,),tuple(range(n-1))+(0,))
    w=(1,)+((0,)*(n-1)+(1,))*(n-2)
    M,G=data(n,fs,w,distances(n,fs))
    assert (len(M),len(G))==(78,65)
    def q(J):
        return rank(M+sum((G[i] for i in J),[]))-len(M)
    assert max(q(J) for J in combinations(range(65),3))==63
    assert min(q(J) for J in combinations(range(65),64))==65
    assert test(M,G,3)==64 and test(M,G,3,True)==0
    verify_witness(M,G)
    print("classical n=13: triples stop at 64, complement and witness passed")

if __name__=="__main__":
    rng=random.Random(732)
    for n in range(6,11):
        words=prior=single=pair=triple=checked=0
        for fs in lib["lib"]["old"]["lib"]["samples"](n,rng):
            d=None
            for w in islice(shortest(n,fs),2):
                words+=1
                if d is None:d=distances(n,fs)
                m,a,nums=lib["test"](n,fs,w,d)
                checked+=int(check_bound(n,fs,w,d))
                if nums[1]==a:
                    prior+=1
                    continue
                M,G=data(n,fs,w,d)
                verify_witness(M,G)
                if nums[2]==a:single+=1
                elif not test(M,G):pair+=1
                else:
                    assert test(M,G,3)==0
                    triple+=1
        print(n,words,prior,single,pair,triple,checked,flush=True)
    classical()
