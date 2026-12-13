# A unique possible two-dimensional split and a deficit bound

Use the [enlarged spaces](eleven-slots.md) of a shortest reset word
of length L, over the rationals. We consider internal positions only.
Let S_i be the prefix image, T_i the remaining suffix, B_i its fibre
functions modulo constants, W_i = B_i + B_(i+1), and C_i the tensor
product of output differences on S_i with W_i. Call i low if dim W_i
is two. This is the minimum possible internal height.

**Results.** In any inclusion-minimal failure of the actual dimension
inequality there is at most one unordered nontrivial bipartition of
the output support whose crossing positions together have only two
dimensions of suffix functions. Such a split must be crossed by a
specific consecutive triple. Every state of the support occurs in
at least four selected images.

For selections consisting entirely of low positions we also give
a quantitative bound. In particular, if a forest-layer packing can
leave at most two positions unmatched, the actual enlarged spaces
admit simultaneous independent rank-one representatives. There is
no restriction on the number of selected positions or states.

## Counting repeated spaces by chronology

Write t_i for the image size of T_i. These sizes are nondecreasing.
For i internal, t_i ≥ 2, and T_(i+1) separates some states in S_i
by single-letter deletion. Hence dim W_i ≥ t_i. Whenever i < j,
T_j is nonconstant on S_i by interval deletion. Thus the suffix
partitions at distinct positions are distinct, including at L.

Every low position has t_i = 2. Normalize the indicator of the block
avoiding a fixed reference state by using its literal zero-one values.
Different two-block partitions give distinct nonzero indicators. In
a space of dimension r modulo constants there are at most 2^r−1
such indicators. Indeed normalize every function to vanish at the
reference state, then restrict to r independent coordinate columns.

Fix a two-dimensional W. At most three low positions have W_i = W.
If three occur, they exhaust the three possible binary indicators.
At the first two of these positions the next suffix still has two
blocks by monotonicity, and its indicator also belongs to W. Since
suffix partitions never repeat, the three positions must be
k−2,k−1,k. At k+1 the suffix has exactly three blocks, since two
would require a fourth indicator and dim B_(k+1) ≤ 2. Thus k is the
last position with two suffix blocks. In particular **at most one**
space occurs three times in the word.

In that case W = B_(k+1). The three earlier two-block partitions
each isolate a different one of the three T_(k+1) blocks. Their
prefix images each meet exactly the two non-isolated blocks, since
their own suffix collapses them and T_(k+1) does not. No state can
belong to all three images. Every still earlier prefix image meets
all three blocks by deletion against the three isolating partitions.

## Minimal failures of the actual rank test

Let I be minimal with R = dim sum_(i in I) C_i < |I|. Thus R = |I|−1
and every proper subcollection passes its dimension inequality.
The cliques on the S_i connect their union, since separate components
have independent output supports.

For any nontrivial split of this union write J for the positions
meeting both sides and w for the dimension of the sum of their W_i.
Summing the output rows on one side has image of dimension w and
kills the spaces outside J. Consequently

    |I|−1 ≥ |I|−|J| + w,     so |J| ≥ w+1.

In particular w ≥ 2. If w = 2 then at least three positions have
the same two-dimensional W. By chronology J is exactly the unique
triple above. If two different unordered splits had w = 2, their
two side sums on output differences would be independent, since
their nonconstant indicators are not proportional modulo constants.
All selected output differences span the full sum-zero space on
the union by connectivity. Only the triple can contribute to these
two sums. Its output differences therefore map onto two dimensions,
and each comes with the same entire W. The joint projection has
rank four, contradicting |J| = 3 and minimality.

A split isolating one state cannot have w = 2 since that state would
be in all three images. Hence every state occurs at least four times.

## Counting low positions after joint projection

Now let I be **any** nonempty selection of m low positions. Use a
spanning forest of their cliques with t edges, retaining a source
position for each edge e and writing W_e for the corresponding space.
All weights are two, so the [forest score](forest-layers.md) is
F = 2t. Write delta = R−2t. Then

    m ≤ t+1                                  if delta = 0,
    m ≤ t + delta (2^(delta+2) − 2)          if delta ≥ 1.

To prove this, use the [joint projection lemma](joint-cuts.md).
Choose q ≤ delta forest coordinates projecting the residual space
injectively, taking q = 0 for delta zero and q ≥ 1 otherwise.
Remove the corresponding edges. Each position wholly within a
remaining piece has W_i = W_e along every path between its states:
the joint projection forces containment, and dimensions agree.

Group those internal-to-piece positions by their common W_i. A group
using one tree edge can contain only one position, since its image
would have to be exactly that pair, and prefix images are distinct.
A group with two or three positions therefore uses at least two
edges. Different groups use disjoint edges, as their labels differ.
The count is at most t−q, plus one only if the unique triple is
entirely internal to the pieces. This proves the first inequality.

Every other position crosses a removed edge's fundamental cut in the
original forest. On any such cut the dimension of the crossing
functions is at most 2+delta by projection to that coordinate.
There are at most 2^(2+delta)−1 crossing positions by counting their
distinct two-block indicators. If the internal count needs the extra
one for a triple, each nonempty crossing list saves at least one:
its last position precedes k, so the next suffix supplies one more
distinct two-block indicator in the same space. As q ≥ 1 we obtain

    m ≤ t−q + q (2^(2+delta)−1).

This implies the claimed bound. The counting proof works over GF(2)
as well, using ranks in that field.

## Consequence for simultaneous representatives

Suppose a low selection fails the actual rational rank inequality.
For delta zero, m ≤ t+1 ≤ 2t is impossible. For delta one,

    2t+2 ≤ m ≤ t+6,

so t ≤ 4 and m ≤ 10. This is excluded by the earlier
[eleven-position theorem](eleven-slots.md), whose proof uses a finite
classification. Thus delta ≥ 2 and m−F ≥ delta+1 ≥ 3.
More generally t ≤ delta (2^(delta+2)−3)−1 for any such failure.

If a layer packing misses at most two positions, restricting it to
any subcollection shows that its forest deficit is at most two there
as well. Hence every subcollection passes the rational rank inequality.
Apply [Rado's theorem](shortest-cuts.md) on rank-one bases. This
conclusion concerns low positions only. The split restriction above
also applies to mixed internal selections. Neither statement settles
the general Černý conjecture.

## Checks

Run [check-two-dimensional-cuts.py](check-two-dimensional-cuts.py)
with Python 3.10+ and assertions enabled. It enumerates all shortest
words for unordered pairs of distinct labelled maps on two through
four states. For each word it checks repetition and the triple
restriction and tests the counting bounds by direct binary elimination
on every nonempty low subcollection.

| states | words | low subcollections | words with a triple |
|---|---:|---:|---:|
| 2 | 6 | 0 | 0 |
| 3 | 354 | 396 | 12 |
| 4 | 36900 | 40224 | 240 |

The classical words at n = 3 through 10 are also checked. These
computations illustrate the counting argument. They do not assume
an actual deficient family exists. The arguments are not formalized
in a proof assistant.
