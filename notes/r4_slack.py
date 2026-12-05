"""Best pair segments with bounded individual additive excess."""
from functools import lru_cache
from itertools import combinations
from r3_e import shortest

def solve(maps, slack):
    @lru_cache(None)
    def dist(p):
        return len(shortest(maps,p))
    @lru_cache(None)
    def best(s):
        if len(s)==1:
            return 0,[]
        candidates=[]
        for pair in combinations(sorted(s),2):
            p=frozenset(pair)
            todo=[(s,p,'')]
            while todo:
                t,q,w=todo.pop()
                if len(q)==1:
                    size,path=best(t)
                    candidates.append((len(w)+size,[(pair,w,len(w)-dist(p))]+path))
                elif len(w)+dist(q)<=dist(p)+slack:
                    for i,f in enumerate(maps):
                        u=frozenset(f[x] for x in q)
                        if len(w)+1+dist(u)<=dist(p)+slack:
                            todo.append((frozenset(f[x] for x in t),u,w+chr(97+i)))
        return min(candidates)
    return best(frozenset(range(len(maps[0]))))

if __name__=='__main__':
    fs=((0,3,3,1,4),(0,2,1,3,4),(1,0,2,4,3))
    for h in range(3):
        print(h,solve(fs,h))
