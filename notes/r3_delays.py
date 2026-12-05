"""Two-block examples in the six residual size profiles, exact independent BFS."""
from collections import deque
import json


def machine(s):
    # Y has one representative per colour and two delay chains.
    n=s+8
    first=list(range(16,16+(s-8)//2))
    second=list(range(16+len(first),n))
    colour=list(range(8))+list(range(8))+[0]*len(first)+[4]*len(second)
    stay=list(range(n))
    for path in ([8]+first+[12],[12]+second+[9]):
        for p,q in zip(path,path[1:]):
            stay[p]=q
    swap=[8+i for i in range(8)]+colour[8:]
    enter=[8+i for i in range(8)]+stay[8:]
    perm=[i//4*4+(i+1)%4 for i in range(8)]
    rotate=perm+[8+perm[c] for c in colour[8:]]
    return [swap,enter,rotate]


def run(s):
    maps=machine(s)
    n=s+8
    Q=frozenset(range(n)); X=frozenset(range(8))
    for p in Q:
        reached={p}
        for _ in Q:
            reached |= {f[i] for f in maps for i in reached}
        assert reached==Q
    def bfs(starts,neighbours,done):
        paths={q:'' for q in starts}
        todo=deque(paths)
        while todo:
            p=todo.popleft()
            if done(p):
                return paths[p],len(paths)
            for a,q in zip('acb',neighbours(p)):
                if q not in paths:
                    paths[q]=paths[p]+a
                    todo.append(q)
        raise AssertionError('unreachable target')
    forward=lambda S:[frozenset(f[i] for i in S) for f in maps]
    inverse=lambda S:[frozenset(i for i in Q if f[i] in S) for f in maps]
    w,seen=bfs([Q],forward,lambda S:len(S)==1)
    rev,back=bfs([frozenset([i]) for i in Q],inverse,lambda S:S==Q)
    assert len(w)==len(rev)
    drop,_=bfs([X],forward,lambda S:S<X)
    return dict(s=s,maps=maps,L=len(w),reset=w,reverse_reset=rev[::-1],
                first_singular_return=drop,forward_seen=seen,inverse_seen=back)


if __name__=='__main__':
    for s in range(16,22):
        print(json.dumps(run(s)))
