from itertools import combinations
import z3 as z

def instance(n, latest):
    V=range(n)
    E=list(combinations(V,2))
    s=z.SolverFor("QF_LRA")
    T=[z.Real("t%d"%i) for i in range(len(E))]
    D=[[z.Bool("d%d_%d"%(i,v)) for v in V] for i in range(len(E))]
    A=[z.Real("a%d"%i) for i in range(len(E))]
    for i,(u,v) in enumerate(E):
        live=T[i]>0
        s.add((A[i]!=0)==live,D[i][u]==live,D[i][v]==live,z.Not(z.And(D[i])))
        for w in V:s.add(z.Implies(D[i][w],live))
        for j,(x,y) in enumerate(E):
            if i!=j:
                s.add(z.Implies(z.And(D[i][x],D[i][y],T[j]>0),T[i]<T[j]))
    for x in V:
        L=[i for i,e in enumerate(E) if x in e]
        c=z.Real("c%d"%x)
        s.add(c!=0,z.AtLeast(*[T[i]>0 for i in L],3))
        for v in V:
            s.add(z.Sum([z.If(D[i][v],A[i] if E[i][0]==x else -A[i],0)
                         for i in L])==c)
        if latest and x>0:
            s.add(z.Or([z.And(T[i]>0,T[i]<=T[0]) for i in L]))
    s.add(A[0]==1)
    if latest:
        s.add(T[4]>0)
        for i in range(1,n-1):
            s.add(z.Implies(T[i]>0,z.And(T[i-1]>0,T[i-1]<T[i])))
    else:
        s.add(T[0]==1,*[z.Or(t<=0,t>1) for t in T[1:]])
        for v in range(2,n-1):
            s.add(z.Implies(D[0][v+1],D[0][v]))
    return s

if __name__=="__main__":
    print(z.get_version_string(),flush=True)
    for n in (5,6):
        result=instance(n,False).check()
        print(n,"first edge",result,flush=True)
        assert result==z.unsat
    for n in (6,7):
        result=instance(n,True).check()
        print(n,"latest start",result,flush=True)
        assert result==z.unsat

