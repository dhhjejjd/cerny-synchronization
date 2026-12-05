"""Independently check the strongly connected split of D'' (Python 3)."""
from first_letter import certificate


def transitions(m):
    if m < 4:
        raise ValueError("use m >= 4")
    high = (m,) + tuple(range(2, m)) + (1, 2)
    low = tuple(range(1, m - 1)) + (0, 0, 2)
    return high, low


def image(states, word, maps):
    for x in word:
        states = {maps[x][s] for s in states}
    return states


if __name__ == "__main__":
    for m in range(4, 15):
        a, b = transitions(m)
        states = set(range(m + 1))
        assert (len(set(a)), len(set(b))) == (m, m - 1)
        for q in states:
            reached = {q}
            for _ in states:
                reached |= {f[s] for f in (a, b) for s in reached}
            assert reached == states
        word = ("a" + "b" * (m - 1)) * (m - 3) + "ab"
        assert len(image(states, word, {"a": a, "b": b})) == 1
        L = (m - 1) * (m - 2)
        lengths = tuple(map(len, certificate(a, b)))
        assert lengths == (L, L, L + 1)
        print(m + 1, lengths)
