# Pivot orders for suffixes of rank two

In the [forest test](forest-cuts.md), each cut i has prefix image S_i
and a remaining suffix T_i. When T_i has rank two, there is just one
exterior fibre F_i, the fibre disjoint from S_i. A state order assigns
cut i to the first member of F_i. At each state the assigned cuts must
admit a forest with one edge per cut, both ends in its S_i.

The results below concern any chosen collection of such cuts. They do
not assume that the other cuts can be fitted into the same forests.

## Exact elimination of the order variable

For each remaining state b gather all remaining cuts with b in F_i.
Call b admissible if this group can be covered by a single forest.
Choose **any** admissible state, put it next, and discard its group
and the chosen state. Repeat. An empty list of cuts means success.

This procedure is exact. The first state in any feasible order must
be admissible. Conversely moving an admissible b to the front gives
it exactly its tested group. Every other state only loses cuts, so
its old forest can be restricted. This proves the claim inductively.
If stuck, each candidate first state has a deficient group, certifying
failure of all orders. Each step uses at most n ordinary graphic
independent-transversal tests, as in the preceding note. This avoids
enumerating n! orders. With several exterior fibres per cut, moving
one state forward need not force assignment of all the cuts it touches.

## A positive case for shortest words

Consider cuts with both |S_i|=2 and rank T_i=2. They always admit a
common pivot order and number at most n. The argument needs only
that no deletion of a nonempty contiguous interval still resets.

Represent S_i by an edge. At cut j the two suffix fibres give a
two-colouring separating the ends of every earlier edge, since a
monochromatic earlier edge would give a deletion. The current edge
has equal colours. In particular edges are distinct.

Every edge except possibly the last joins previously disconnected
components. Otherwise its endpoints would be connected by an even
path in the current colouring. Adding the edge makes an odd cycle,
impossible in the colouring at the next chosen cut. Thus all but
the last form a forest, proving the count.

If the last edge closes a cycle, take a vertex b on that cycle in
the exterior fibre of the last cut. Such a vertex exists since the
old path is properly two-coloured. Put b first. The last edge goes
to b, but the two cycle edges incident with b cannot go to b.
No pivot gets the whole cycle, and there is no other cycle.
If the last edge closes no cycle, every order works.

## An infinite separation from matrix independence

For each m ≥ 3 there is a strongly connected four-letter automaton
on n=m+1 states with a reset word of length m(m−1)+1 such that

* deleting any nonempty contiguous interval destroys reset,
* all internal cuts admit simultaneous independent matrix representatives,
* every internal suffix has rank two, yet no pivot order works.

The actual reset threshold is three. This example separates the
certificates on deletion-minimal words and leaves the shortest-word
question open.

Use active states modulo m and an extra state d. Letters a,b,c fix d.
On active states a adds one, b sends 0 to d and fixes the others,
and c sends 0 to d and all other active states to m−1. The fourth
letter h fixes active states and sends d to 0. Connectivity follows
from a,b,h. The word c a b resets. No two letters suffice. The first
letter other than c has image size at least m, whereas every fibre
of every letter has size at most m−1. After c the pair d,m−1 is
separated by every letter.

Take

    W = (b a^(m−1))^(m−1) c.

For 1 ≤ r ≤ m−1 and 0 ≤ t < m, cut after the r-th b and t following
rotations. The missing active states are the cyclic interval

    F = {t−r+1, ..., t}.

Indeed the first b removes zero, each full rotation block subtracts
one and each new b removes zero again. The remaining commands b and
final c test the successive surviving positions t+1 through t+(m−r)
for zero after the intervening rotations. Each is sent to d. None
of the missing positions is tested, so all of them end at m−1.
Hence F is exactly the exterior fibre, and W resets. For two internal
cuts i < j the earlier image contains d and intersects F_j because
the intervals grow in size or are distinct translates of equal size.
This rules out internal deletion. Deletions touching either end
leave a nonconstant suffix, a nonsingleton prefix, or the identity.

For any order let b* be the first active state. At each size r,
exactly r of the m intervals contain b*. All those cuts are forced
to that pivot. Their total m(m−1)/2 exceeds the forest capacity
m−1 on the other m states. This obstruction applies to every order.

On the other hand take the representative

    (e_(t+1) − e_d) 1_F^t

with active indices modulo m. For fixed t the m−1 indicators are
independent by successive differences of nested intervals. Restriction
to the sum-zero space preserves this since each indicator vanishes
at d. The output vectors for different t form a basis there. This
proves simultaneous independence of all m(m−1) matrices.

## Checks and limits

Run [the Python check](check-pivot-orders.py) with
`python notes/check-pivot-orders.py` from the repository root.
It uses the adjacent forest, BFS and modular elimination helpers.
For n=4 through 16 it checks the family, all deletions, the true
threshold by BFS, elimination failure and full representative rank
modulo 1,000,003. It additionally tries every order through n=6.
For unordered pairs of distinct transformations on 2, 3 and 4
labelled states the rank-two suffix subcollection passed elimination
on all 6, 354 and 36,900 shortest words respectively.

The general arguments are paper proofs with finite executable checks,
without proof-assistant formalization here. The graph criterion uses
the independent-transversal framework cited in the preceding note.
No priority claim is made. It remains unresolved here whether every
synchronizing automaton admits some shortest word passing the full
forest test, or even whether the rank-two suffix elimination can
ever get stuck on a shortest word.
