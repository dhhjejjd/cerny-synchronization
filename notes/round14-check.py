"""Check the boundary-padded rooted criterion by reverse product reachability.
Usage: python round14-check.py table.json 0
JSON: a nonempty list of letters, each a list of n destinations in 0,...,n-1.
Word certificates use zero-based letter indices, read left to right.
"""
import json
import sys
from collections import deque
from itertools import combinations, product


def inverse_letters(table):
    if not isinstance(table, list) or not table or not isinstance(table[0], list):
        raise ValueError("expected a nonempty list of transition lists")
    n = len(table[0])
    if n < 2:
        raise ValueError("at least two states required")
    reverse = []
    for letter in table:
        if not isinstance(letter, list) or len(letter) != n:
            raise ValueError("inconsistent alphabet table")
        incoming = [[] for _ in range(n)]
        for i, y in enumerate(letter):
            if type(y) is not int or not 0 <= y < n:
                raise ValueError("invalid destination")
            incoming[y].append(i)
        reverse.append(incoming)
    return n, reverse


def backwards(reverse, seeds):
    links = {q: None for q in seeds}
    queue = deque(links)
    while queue:
        q = queue.popleft()
        for a, incoming in enumerate(reverse):
            for p in product(*(incoming[y] for y in q)):
                if p not in links:
                    links[p] = (a, q)
                    queue.append(p)
    return links


def witness(links, q):
    word = []
    while links[q] is not None:
        a, q = links[q]
        word.append(a)
    return word


def check(table, z):
    n, reverse = inverse_letters(table)
    if not 0 <= z < n:
        raise ValueError("target out of range")
    states = range(n)
    pairs = backwards(reverse, ((i, i) for i in states))
    if len(pairs) != n*n:
        return {"synchronizing": False}
    possible = backwards(reverse, [(z,)])
    if len(possible) != n:
        return {"synchronizing": True, "resettable_target": False}
    others = [x for x in states if x != z]
    links = backwards(reverse, ((z, z, a, b) for a in others for b in others))
    safe, obstructions = [], {}
    for root in states:
        found = False
        for triple in combinations((x for x in states if x != root), 3):
            quartet = (root, *triple)
            triangle = list(combinations(triple, 2))
            star = [(root, x) for x in triple]
            for pairs_to_cut in (triangle, star):
                tests = [(*pair, *(x for x in quartet if x not in pair)) for pair in pairs_to_cut]
                if all(q in links for q in tests):
                    obstructions[root] = [
                        {"pair": list(q[:2]), "excluded": list(q[2:]),
                         "letters": witness(links, q)} for q in tests
                    ]
                    found = True
                    break
            if found:
                break
        if not found:
            safe.append(root)
    return {"synchronizing": True, "resettable_target": True, "safe_anchors": safe,
            "obstructions": obstructions}


def regression():
    for n in range(2, 10):
        cyclic = [list(range(1,n)) + [0], [1] + list(range(1,n))]
        assert check(cyclic, 1)["safe_anchors"] == list(range(n))
    n = 5
    star = [[a if s in (1, i) else b for s in range(n)]
            for i in (2,3,4) for a in range(n) for b in range(n) if a != b]
    assert 0 in check(star, 1)["safe_anchors"]
    # All rank-two bipartitions on four states can cut out every ordered pair.
    all_cuts = [[0 if mask & (1 << i) else 1 for i in range(4)]
                for mask in range(1,15)]
    result = check(all_cuts, 0)
    assert not result["safe_anchors"]
    for obstruction in result["obstructions"].values():
        for cert in obstruction:
            output = cert["pair"] + cert["excluded"]
            for a in cert["letters"]:
                output = [all_cuts[a][y] for y in output]
            assert output[:2] == [0,0] and all(y != 0 for y in output[2:])
    assert not check([[1,0]],0)["synchronizing"]
    assert not check([[0,0]],1)["resettable_target"]
    print("Passed cyclic sizes 2..9, noncircular star, witnessed four-state obstruction, and two input-scope controls.")


if __name__ == "__main__":
    if sys.argv[1:] == ["--regression"]:
        regression()
    else:
        with open(sys.argv[1], encoding="utf-8-sig") as data:
            print(json.dumps(check(json.load(data), int(sys.argv[2])), indent=2))
