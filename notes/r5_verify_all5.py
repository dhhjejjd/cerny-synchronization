"""Independent labelled first-layer representative search using letter preimage unions."""
from itertools import combinations, permutations, product
from functools import cache
from collections import Counter
P=list(combinations(range(5),2)); F=list(product(range(5),repeat=5)); N=1023
pm=[sum(1<<x for x in p) for p in P]
images=[[sum(1<<y for y in {f[x] for x in range(5) if s>>x&1}) for s in range(32)] for f in F]
rows=[[pm.index(row[v]) if row[v] in pm else 10 for v in pm] for row in images]
reps=[f for f in F if len(set(f))==5]
orbit=[[P.index(tuple(sorted((f[x],f[y])))) for x,y in P] for f in reps]
bits=lambda s:[i for i in range(10) if s>>i&1]
@cache
def perm(i,s):return sum(1<<orbit[i][j] for j in bits(s))
sets=[[sum(1<<i for i,p in enumerate(pm) if s&p==p) for s in range(32) if s.bit_count()==r] for r in (2,3,4,5)]
cnt=Counter();bad=Counter();examples={};types=Counter()
def visit(hist,left,pool,group):
 level=len(hist); lim=level+left.bit_count(); pos=[0]*11
 for j,h in enumerate(hist,1):
  for i in bits(h):pos[i]=j
 possible=sum(min(cap,max(min(pos[i] or lim for i in bits(s)) for s in part)) for cap,part in zip([10,6,3,1],sets))
 if possible<=16:return
 if not left:
  cnt['profiles']+=1;weight=120//len(group)
  for sel in range(1,1<<len(pool)):
   chosen=[a for j,a in enumerate(pool) if sel>>j&1]
   if any(all(pos[i]!=pos[rows[a][i]]+1 for a in chosen) for i in range(10)):continue
   cnt['alphabets']+=weight
   def solve(slack):
    @cache
    def g(s):
     if s.bit_count()==1:return 0
     return min(w(i,s,pos[i]+slack) for i,p in enumerate(pm) if p&s==p)
    @cache
    def w(i,s,h):
     if i==10:return g(s)
     if h<pos[i]:return 100
     return 1+min(w(rows[a][i],images[a][s],h-1) for a in chosen)
    return g(31)
   v=solve(0)
   if v>16:
    u=solve(1); bad[v,u,len(chosen)]+=weight
    examples[v,u]=[F[a] for a in chosen]
    def encode(f,p):
     t=[0]*5
     for x in range(5):t[p[x]]=p[f[x]]
     return tuple(t)
    canonical=min(tuple(sorted(encode(F[a],p) for a in chosen)) for p in reps)
    types[canonical]+=weight
  return
 prev=hist[-1] if hist else 1024
 child={}
 for a in pool:
  m=sum(1<<i for i in bits(left) if prev>>rows[a][i]&1)
  child.setdefault(m,[]).append(a)
 opts={0}
 for m in child:
  opts|={v|m for v in opts}
 for v in opts-{0}:
  if any(perm(i,v)<v for i in group):continue
  nxt=[a for m,aa in child.items() if m&v==m for a in aa]
  if any(all(pos[i]!=1+pos[rows[a][i]] or (rows[a][i]!=10 and pos[rows[a][i]]==0) for a in nxt) for i in bits(N^left)):continue
  visit(hist+[v],left^v,nxt,[i for i in group if perm(i,v)==v])
visit([],N,list(range(len(F))),list(range(120)))
print(cnt,bad,examples);print("isomorphism types",len(types),list(types.values()))
if __name__=='__main__':
 from r3_e import shortest
 from r4_slack import solve
 for maps,number in sorted(types.items()):
  word=shortest(maps,frozenset(range(5)))
  print('class',maps,'labelled',number,'L',len(word),'word',word,
        'G0,G1',solve(maps,0)[0],solve(maps,1)[0])

