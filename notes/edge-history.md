# Bounding a contraction policy by histories of small edge sets

The [simultaneous price test](tight-prices.md) needed an invariant
family of edge sets. Here a forward calculation derives bounds on
simultaneous occurrence and elapsed cost from the transition table
and a local policy. It uses no reset word and no edge prices.

Let a prefix p have image R. Take a tree T spanning R (extra vertices
are harmless), r=|T| counting edges. Order the unordered state pairs
and give each pair e a nonempty finite menu of words merging e. For
example, use a shortest pair word from a reverse pair search. Only
pairs that can be selected need menus. In the calculation below we
assume all pairs have menus for simplicity.

On a nonempty edge set take the first present pair e and any word
w from its menu. Replace all edges by their images, dropping loops
and duplicates. Write I_w(F) for this set image. At least one edge
disappears. From T this process resets the prefix image in at most
r rounds since the images of a connected graph stay connected.

We bound the largest total cost **over all initial subsets of T**
and all menu choices. A subset need not itself connect R; the
quantity measured is time to the empty edge set. Including subsets
makes a local calculation possible.

## A hierarchy with a fixed-width polynomial algorithm

Fix 1 <= h <= r. Use -infinity for an absent entry. At round i the
table D_i(F) for nonempty edge sets of size at most h bounds the
elapsed length after i moves whenever all edges of F are present.
Start with zero on subsets of T and absent entries elsewhere.

Initialize the next table to absent. For every pivot e with finite
singleton entry, every menu word w for e and every nonempty F of
at most h pairs **later** than e, put

    a = min D_i(J) over nonempty J contained in F union {e}, |J| <= h.

If a is finite and G=I_w(F) is nonempty, update

    D_(i+1)(G) = max(D_(i+1)(G), a + |w|).

Let B_h be the maximum of zero and all D_i({e}) + |w| over these
pivots and menu choices at rounds 0 through r-1, including moves
with no surviving edge. The reset bound is |p|+B_h.

**Theorem.** The bounds B_h are nonincreasing in h. At h=r the
bound B_r equals the exact worst policy cost over the specified
subsets and choices. At any fixed h the computation is polynomial
in n and the explicit menu data. With N=binom(n,2), each layer
uses O_h(N^h) entries and at most O_h(N^h) candidate sets per
pivot and menu word after precomputing pair images.

**Proof.** For any actual move and a nonempty selection G of at
most h output edges, choose one surviving input edge per output.
These inputs F all follow e. All tested subsets J are present
simultaneously, so their minimum upper bound still covers the
elapsed cost. The update covers G. This proves soundness by
induction, and counting the last pivot covers termination.

The tables are downward closed in the following sense: passing to
a nonempty subset cannot decrease the entry. Indeed restrict any
producing F to one preimage per desired edge. The minimum then uses
no additional tests. For width h+1, any update of an entry of size
at most h can likewise be reduced to at most h input representatives.
By induction the narrower table gives at least as large a bound on
each retained test and omits the extra tests. Thus B_h >= B_(h+1).

At full width no finite set at round i has more than r-i edges:
the whole F union {e} is tested whenever its size is <= r. At round
zero, an apparent exception with |F|=r would require r+1 distinct
edges in T by the singleton tests. At later rounds |F|=r is already
impossible by the entry of F itself. This proves the size bound
inductively. Consequently the minimum for every finite update is
the entry for F union {e}. By induction it is attained with **exactly**
that set present: at round zero every subset is available, and
applying w now gives exactly G. In particular finite singleton
entries can be followed by their menu move to finish. This proves
exactness.

## Two edges suffice on the six-state obstruction

Use the [six-state example](tight-prices.md), prefix b and initial
tree {13,15,24,25}. Give priority to 13,45,25,24,15 in that order,
then the remaining pairs in lexicographic order. Use the first
lexicographic shortest pair word with a before b. The first five
menus are respectively aab, ababaab, babaab, aababaab, abaab.

The values of B_1 through B_4 are 29,24,24,24. Thus tracking two
edges certifies the exact reset threshold 25 including the prefix,
without supplying any of the previous invariant clauses. The order
and tree here were taken from the earlier analysis. This is not an
automatic method for finding optimal policies.

On the classical cycle the [path policy](peeling.md) already works
at width one: give path edges priority in increasing order and use
the stated words. Any later path edge maps to a path edge. Hence
only path edges can be propagated, each move costs at most n, and
there are n-2 rounds after the prefix.

## No fixed width approximates policy cost within a constant

Fix h>=1 and take t>h. Use a star with centre 0 and three types of
leaves in this priority order:

* a selector for each h-subset J of {1,...,t};
* t sources x_i;
* t targets y_i in increasing index order.

Every letter fixes 0. A prefix letter sends targets to 0 and fixes
the other leaves. Use the tree T of selector and source spokes.
The following one-letter menus are deterministic. Unspecified
nonstar pairs may be put last and given arbitrary merging words;
a prefix followed by the source letter resets all states.

* A selector J sends every selector to 0 and sends x_i to y_i
  for i in J and to 0 otherwise. It fixes targets.
* The source letter sends all sources and selectors to 0 and fixes
  targets.
* Target i sends just y_i to 0 and fixes all other states.

Each selected word is shortest for its own spoke. The exact worst
cost after the prefix is h+1: a selector leaves at most h targets,
and equality occurs with all sources present. Without selectors
the source letter finishes immediately.

At width h the first update gives value one to **every** nonempty
set of at most h target spokes. For each such set choose a covering
selector and the corresponding sources. Only target spokes remain
in the table. At every following move, removing the least remaining
index leaves all entries of size at most h on the remaining suffix
finite, with the elapsed round number as value: even when the pivot
and F together have h+1 elements, all their tested subsets are
present. No index smaller than the new suffix can survive since
the pivot must be earlier. Hence B_h=t+1; the horizon |T| is long
enough. At width h+1 the first update has no set larger than h.
Thereafter the largest finite size drops by one per round since
the pivot and surviving inputs must pass the joint test. Thus
B_(h+1)=h+1.

The ratio (t+1)/(h+1) is unbounded for fixed h. This concerns
estimation of a given policy. It does not rule out the square
bound, a different policy or a different abstraction.

## Checks

Run [the Python checker](check-edge-history.py) with assertions
enabled. It reproduces the six-state calculation and checks the
gap for 1 <= h < t <= 5. It compares monotonicity and full-width
exactness with independent recursion on all subsets of an initial
star for all 5, 270 and 25728 synchronizing unordered distinct
letter pairs in degrees 2,3,4 respectively. There the priority is
increasing pair distance with lexicographic ties. These last tests
check the algorithm, not a universal square inequality. There is
no proof-assistant verification or priority claim. The unrestricted
conjecture remains open.
