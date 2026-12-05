from r4_slack import solve
from r3_e import shortest
base=((0,3,3,1,4),(0,2,1,3,4),(1,0,2,4,3))
def clock(t):
    return [tuple(t*f[q] if j==t-1 else t*q for q in range(5) for j in range(t)) for f in base]+[tuple(t*q+min(j+1,t-1) for q in range(5) for j in range(t))]
if __name__=='__main__':
    for t in (2,3):
        a=clock(t)
        print(t,len(shortest(a,frozenset(range(5*t)))),[solve(a,h)[0] for h in range(t+1)])
