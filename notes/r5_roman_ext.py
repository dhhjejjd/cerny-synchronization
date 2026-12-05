from itertools import product
from collections import Counter,deque
from functools import cache
from r4_roman import F

def evaluate(fs):
 n=len(fs[0]); full=(1<<n)-1
 maps=[[sum(1<<q for q in {f[i] for i in range(n) if s>>i&1}) for s in range(full+1)] for f in fs]
 rev=[[] for i in range(full+1)]
 for s in range(1,full+1):
  for f in maps: rev[f[s]].append(s)
 queue=deque(1<<i for i in range(n));d={s:0 for s in queue}
 while queue:
  s=queue.popleft()
  for z in rev[s]:
   if z not in d:d[z]=d[s]+1;queue.append(z)
 pairs=[p for p in d if p.bit_count()==2]
 @cache
 def best(s):
  if s.bit_count()==1:return 0
  return min(d[p]+segment(s,p,1) for p in pairs if s&p==p)
 @cache
 def segment(s,p,h):
  if p.bit_count()==1:return best(s)
  return min(c+segment(f[s],f[p],h-c) for f in maps if (c:=1+d[f[p]]-d[p])<=h)
 result=d[full],best(full)
 best.cache_clear();segment.cache_clear()
 return result

if __name__=='__main__':
 hist=Counter(evaluate((*F,f)) for f in product(range(5),repeat=5))
 print(sorted(hist.items()))
