"""Strongly connected split of AGV D'' (0-based). Python 3.10+."""
from collections import deque
from first_letter import forward


def split(m):
    # The new state m projects to 1; x is the low-rank letter.
    proj = list(range(m)) + [1]
    x = tuple(i+1 if i<m-2 else 0 for i in proj)
    y = tuple(m if i==0 else (1 if i==m-1 else i+1) for i in proj)
    return x,y


def reach(start, transitions):
    reached = {start}
    todo = deque(reached)
    while todo:
        q = todo.popleft()
        for f in transitions:
            if f[q] not in reached:
                reached.add(f[q])
                todo.append(f[q])
    return reached


if __name__ == '__main__':
    for m in range(4,15):
        x,y = split(m)
        Q = range(m+1)
        assert all(len(reach(i,(x,y))) == m+1 for i in Q)
        assert (len(set(x)),len(set(y))) == (m-1,m)
        words = [forward(s,(x,y)) for s in (Q,x,y)]
        L=(m-1)*(m-2)
        assert [len(w) for w in words] == [L,L,L-1]
        print(m+1,L,L+1,(m*m)-L)
