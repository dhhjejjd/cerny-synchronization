"""Independent shortest-word check for the two explicit families. Python 3."""
from collections import deque
from math import comb


def star(n):
    letters = [tuple(0 if i == 1 else i for i in range(n))]
    for i in range(1, n - 1):
        transposition = list(range(n))
        transposition[i], transposition[i+1] = i+1, i
        letters.append(tuple(transposition))
    return letters


def biclique(n):
    assert n >= 6
    if n % 2:
        last = n - 1
        fold = [0] * n
        fold[0] = 1
        for i in range(2, last, 2):
            fold[i] = i - 1
        advance = list(range(1, n)) + [1]
        return [tuple(fold), tuple(advance)]
    return [
        tuple(0 if i % 2 == 0 or i == n-1 else i for i in range(n)),
        tuple((i+1) % n for i in range(n)),
    ]


def forward(letters):
    full = frozenset(range(len(letters[0])))
    queue = deque([(full, 0)])
    seen = {full}
    while queue:
        subset, distance = queue.popleft()
        if len(subset) == 1:
            return distance
        for letter in letters:
            image = frozenset(letter[i] for i in subset)
            if image not in seen:
                seen.add(image)
                queue.append((image, distance+1))
    raise ValueError("unreachable singleton")


def inverse(letters):
    n = len(letters[0])
    full = (1 << n) - 1
    seen = {1 << i for i in range(n)}
    queue = deque((mask, 0) for mask in seen)
    while queue:
        mask, distance = queue.popleft()
        if mask == full:
            return distance
        for letter in letters:
            preimage = sum(1 << i for i, target in enumerate(letter)
                           if mask & (1 << target))
            if preimage not in seen:
                seen.add(preimage)
                queue.append((preimage, distance+1))
    raise ValueError("unreachable full preimage")


if __name__ == "__main__":
    for name, build, sizes, bound in [
        ("star", star, range(2, 13), lambda n: comb(n, 2)),
        ("biclique", biclique, range(6, 17), lambda n: n+1),
    ]:
        for n in sizes:
            table = build(n)
            fwd = forward(table)
            rev = inverse(table)
            assert fwd == rev == bound(n), (name, n, fwd, rev)
            print(name, n, fwd, rev)
