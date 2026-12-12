"""Finite cross-checks for eleven-slots.md. Python 3.10+, assertions on."""
from itertools import combinations, product
from pathlib import Path
from fractions import Fraction
import runpy

V = set(range(4))
pairs = list(combinations(sorted(V), 2))


def check_replacement():
    # Last triple 012, omitted label 3. Each of the other triples is earlier.
    count = 0
    for B in pairs:
        for values in product(B, repeat=3):
            if set(values) != set(B):
                continue
            for outside in range(5):  # 4 encodes no label
                f = values + (outside,)
                # Allow every possible split of the two exterior labels.
                for split in product((False, True), repeat=6):
                    def block(i, t):
                        if t == 4 or t in pairs[i]:
                            return 0
                        return t+1 if split[i] else 1

                    assert any(len({block(i, f[x]) for x in V-{missing}})==1
                               for missing in range(3) for i in range(6))
                    count += 1
    assert count == 11520
    print("replacement configurations", count)


def check_bounds():
    for m, r, minimum in [(10, 9, 3), (11, 9, 5)]:
        for degree in range(1, minimum):
            if (m,degree) == (10,1):  # exceptional branch uses four-state classification
                assert 4+degree == 5
            else:
                remaining = 9 if m-degree==10 else min(8,m-degree)
                assert remaining + degree.bit_length() > r
        assert (9 if m==10 else 6) * minimum.bit_length() >= 2*r
    # Lower bounds on eligible incidences in positions 2 through 5.
    eligible = [2] + [5 - (2**(5-i)-1) for i in range(3,6)]
    assert eligible == [2,2,4,5]
    assert sum(u.bit_length() for u in eligible) == 10


def check_example():
    lib = runpy.run_path(str(Path(__file__).with_name("check-delay-obstruction.py")))
    for F,chunks in [lib["timer"](),lib["binary"](1)]:
        Q = range(len(next(iter(F.values()))))
        w = "".join(chunks)
        S = set(Q)
        normal, extra = [], []
        i = 0
        for chunk in chunks[:-1]:
            for a in chunk:
                S = {F[a][x] for x in S}
            i += len(chunk)
            for start, target in [(i,normal),(i+1,extra)]:
                T = list(Q)
                for a in w[start:]:
                    T = [F[a][x] for x in T]
                # Coordinates of the covector on e_j - e_0, j>0.
                for b in set(T)-{T[0]}:
                    for y in S-{min(S)}:
                        target.append({(x,j):Fraction(s) for j in Q if T[j]==b
                                       for x,s in [(min(S),1),(y,-1)]})
        r = lib["rank"](normal)
        h = lib["rank"](normal+extra)
        assert r == 8 and h >= 9
        print(len(Q), "states, ordinary and enlarged ranks", r, h)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check_replacement()
    check_bounds()
    check_example()


