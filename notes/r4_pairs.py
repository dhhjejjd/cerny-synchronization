"""Exact original and shortest-pair-segment costs for existing AGV tables."""
from catalog import families
from r3_c import trace
from r3_e import shortest

if __name__ == '__main__':
    for name, maps in families.items():
        word = shortest(maps, frozenset(range(7)))
        value = trace(maps)[4]
        print(name, 'L', len(word), 'G', value)
    for name, rows in [('Kari',['231645','124336']),('Roman',['14425','13245','21354']),('A7',['5555167','1243567','2316745'])]:
        maps=tuple(tuple(int(x)-1 for x in row) for row in rows)
        word=shortest(maps,frozenset(range(len(rows[0]))))
        print(name, 'L',len(word),'G',trace(maps)[4])
