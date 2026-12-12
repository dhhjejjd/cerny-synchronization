# Opposite orders for simultaneous row choices

We use the [cut spaces](shortest-cuts.md) of a shortest reset word.
At internal cut i write S_i for the prefix image, T_i for the remaining
suffix map, and B_i for the indicators of its fibres disjoint from S_i.
Use the [faithful lift](forest-cuts.md) over any field. The binary
certificates below lift to rational independence by an odd minor.

## One order and a direct lift

Fix a total order p of the states. At each cut i offer the vectors

    e_x f^t,   x in S_i except its first member y_i,   f in B_i.

These are single rows. An independent choice of one per cut gives
independent cut representatives by replacing each chosen e_x with
e_x - e_(y_i). Indeed in a putative relation look at the latest chosen
row with a nonzero coefficient. No correction from an earlier or
equal chosen row reaches it. Independence there gives a contradiction.

For any subcollection I write R_p(I) for the sum over x of the ranks
of the functions offered at x by I. This is the dimension of the
single-row list. Lifting a basis gives

    dim sum_(i in I) A_i >= R_p(I).

This is the single-row elimination bound without transfers in
[the earlier elimination framework](order-gap.md), in reverse order.
The direct lift lets one run a single independent-transversal test
for a common order. By Rado's theorem it succeeds exactly when
R_p(I) >= |I| for every I. The order here concerns output rows,
whereas [the forest pivot test](pivot-orders.md) orders input columns.

## Averaging and a strict improvement criterion

For a uniform order p and any fixed I,

    E R_p(I) >= W(I),

where W is the [weighted row bound](row-slots.md). At x take a basis
of all available functions before removing first members, greedily in
decreasing order of |S_i|. Keep the source label of each basis vector.
It survives with probability 1-1/|S_i|. The expected number surviving
summed over x is exactly W by the level decomposition in that note.

There is equality exactly under the following condition for this
choice of bases. Expand each f from i at each x in S_i in its row
basis. Every basis vector with nonzero coefficient must have a
source set containing S_i. Sufficiency follows because whenever f
survives, every term of its expansion then survives too.

Conversely, let such a term have source set U missing some y in S_i.
Whenever y precedes x and x precedes every other member of U, the
vector f survives while this basis term does not. Uniqueness of the
expansion gives a rank gain of at least one over the surviving basis.
The event has probability 1/(|U|(|U|+1)). This also gives a quantitative
lower bound on the gap from a single violation.

For any probability distribution on orders, if the mean of R_p(I)
exceeds |I|-1 for every nonempty I, the original cut inequalities
follow by integrality. This implication does not require one order
working for all I. A finite uniform list of d orders allows a test
by the [layer construction](row-slots.md). Use one separate row space
per order, d copies of each cut's list offering its choices in all
orders, and d-1 shared extra coordinates. The available dimension is
the sum of the d ranks plus d-1 for any nonempty collection of cuts.

## A reversal theorem for two-block cuts

Let a list of distinct pairs carry two-block partitions, with both
endpoints in the same block at their own index. Suppose every later
partition separates every earlier pair. Use the pair as S_i and the
indicator f_i of the opposite block as the sole function. These
hypotheses hold at all forced cuts (prefix and suffix both of rank
two) by interval deletion. They also hold on taking one witnessing
pair at each tight cut whose suffix has rank two.

**Theorem (binary and rational fields).** At most one vertex has a dependent list of incident
functions. For every order p, either p or its reverse gives independent
single rows for the entire list. A uniform random order fails with
probability at most 1/4.

**Proof.** A relation at x has coefficients a_j on its incident edges
xz_j in chronological order. If their sum is zero, evaluating at z_1
shows a_1=0, since each later function is 1 there. Inductively all
coefficients vanish. Thus the local kernel has dimension at most one,
and a nonzero relation has nonzero sum and nonzero first term.

Let ab be the first pair globally. Away from a,b every incident
function takes opposite binary values at a,b. Work over GF(2), where evaluation at a plus evaluation at b gives the sum
of the coefficients. This rules out a dependence there. Independence
over GF(2) also implies independence over the rationals.

Suppose both a and b have binary relations. The first pair occurs
in both. Take the earliest other edge used by either, say az.
At a, all terms later than az take value 1 at z. Their coefficients
sum to 1 since the entire sum is 1 and the first two used terms
have coefficient 1 each. Hence the indicator of ab takes value 1
at z. At b, every used term after ab comes after az and separates
both ab and az. With only two blocks this puts b and z together,
so its indicator vanishes at z. This contradicts the relation at b.

At the only possible dependent vertex, all edges of the unique
relation must be assigned there to cause failure. The assigned
endpoint is the later one. Reversal switches every assignment.
The relation uses at least three edges because its weight is odd
and a single indicator is nonzero. Being last among the vertex and
all these neighbors has probability at most 1/4. This proves the
claims over GF(2) and the rationals. The same conclusions hold over
any characteristic-zero field.

The probability is attained by the abstract list 01,02,03 with
opposite blocks {2},{1},{1,2} on four states. No shortest-word
realization of this example is needed.

## Classical intervals and finite checks

For the [classical cyclic intervals](shortest-cuts.md) every order
works. Group cuts by the first missing state b after the interval,
choosing its singleton indicator. Within a group the intervals are
nested. Removing the first member in p from each preserves nesting
and decreases each size by one. Thus each successive set in increasing
size order has a fresh row. Distinct b give independent coordinates.

Run [the checker](check-opposite-orders.py) using Python 3 without
optimization. It checks a deficient subcollection on each failed
matching and verifies the actual lifted matrices on each success.
The [previous protocol](row-slots.md) gives the following counts,
using label order first and trying its reverse only on failure.

| n | first order | rescued by reversal | both failed |
|---|---:|---:|---:|
| 3 | 354 | 0 | 0 |
| 4 | 36862 | 38 | 0 |
| 5 | 2390 | 3 | 0 |
| 6 | 2765 | 1 | 0 |
| 7 | 3090 | 0 | 0 |
| 8 | 3430 | 0 | 0 |
| 9 | 3574 | 0 | 0 |
| 10 | 3664 | 0 | 0 |

Only sizes three and four exhaust the specified binary inputs.
For a further check take transformations (3,5,1,4,0,2) and
(0,3,2,5,4,3), the invariant six-state restriction of the
[seven-state example](row-slots.md). On each of its two shortest
words 648 of 720 orders certify all 24 cuts. The remaining 72 have
full-list rank 23 and their reverses succeed. The full-list mean
is 239/10, strictly above W=139/6.

These are paper arguments with finite checks and no proof-assistant
formalization. The two-block theorem uses separation of earlier
pairs and does not handle arbitrary non-tight cuts. Whether opposite
orders suffice in general remains open here, as does the square bound.
