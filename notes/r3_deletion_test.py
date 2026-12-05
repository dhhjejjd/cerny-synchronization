"""First-return actions, computed directly on labelled block-preserving tables."""
from collections import deque
from itertools import product
from random import Random


def threshold(actions, initial, done):
    queue = deque([(initial, 0)])
    seen = {initial}
    while queue:
        state, depth = queue.popleft()
        if done(state):
            return depth
        for action in actions:
            target = frozenset(action[x] for x in state)
            if target not in seen:
                seen.add(target)
                queue.append((target, depth + 1))
    return None


def check(maps, blocks, keep):
    states = frozenset(x for b in blocks for x in b)
    reset = lambda s: len(s) == 1
    real = threshold(maps, states, reset)
    if real is None:
        return False
    if any(threshold(maps, frozenset([0]), lambda s: s == {x}) is None or
           threshold(maps, frozenset([x]), lambda s: s == {0}) is None for x in states):
        return False
    retained = frozenset(x for i in keep for x in blocks[i])
    local = []
    for i in keep:
        start = tuple(blocks[i])
        finishes = {start}
        todo = deque([start])
        seen = {start}
        while todo:
            image = todo.popleft()
            for f in maps:
                t = tuple(f[x] for x in image)
                if t[0] in retained:
                    finishes.add(t)
                elif t not in seen:
                    seen.add(t)
                    todo.append(t)
        local.append(finishes)
    virtual = []
    for choices in product(*local):
        action = dict(zip((x for i in keep for x in blocks[i]),
                          (x for row in choices for x in row)))
        virtual.append(action)
    shorter = threshold(virtual, retained, reset)
    assert shorter is not None
    entry = threshold(maps, states, lambda s: any(s <= set(blocks[i]) for i in keep))
    charge = sum(2**len(b)-len(b)-1 for i,b in enumerate(blocks) if i not in keep)
    assert real <= entry + shorter + charge
    return True


if __name__ == '__main__':
    blocks = [(0,1), (2,3)]
    maps = [tuple(x for row in rows for x in row)
            for rows in product([r for b in blocks for r in product(b,repeat=2)], repeat=2)]
    count = sum(check((f,g), blocks, (1,)) for f in maps for g in maps)
    print('2+2 ordered labelled alphabet pairs', len(maps)**2, 'SC and sync', count)
    blocks.append((4,5))
    rng = Random(803)
    count = 0
    for _ in range(200):
        letters = []
        for _ in range(3):
            table = []
            for _ in blocks:
                target = rng.choice(blocks)
                table.extend(rng.choices(target,k=2))
            letters.append(table)
        first = check(letters, blocks, (1,2))
        second = check(letters, blocks, (1,))
        assert first == second
        count += first
    print('2+2+2 labelled ternary samples',200,'SC and sync',count,'deletion choices',2)
