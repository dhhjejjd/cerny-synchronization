# A gap for every vertex order and a block bound

The [vertex elimination bound](shared-cycles.md) reached the direct
binary rank for some order on each previously reported test. This
fails in general, even for the unique shortest word of a seven-state
automaton. The same example distinguishes exact rank recovery from
the weaker inequalities needed for the [cut criterion](shortest-cuts.md).

## A finite counterexample to exactness

On states 0 through 6 use transformations in image-list notation

    a = (2,3,6,5,1,0,4)
    b = (6,3,5,2,0,3,1).

The unique shortest reset is b^4 a^5 b^4. Number cuts by the number
of letters already read. Form the full edge spaces W_xy for a set I
by spanning the indicators of all exterior suffix fibres at cuts in I
whose prefix images contain x and y. No representative choices are fixed.
Let R be the dimension of the span of the matrices (e_x − e_y) f
for f in W_xy. As before the zero diagonal makes restriction to the
sum-zero space injective on this span.

For each field the best value below is the maximum of the single
vertex bound over all 5,040 orders.

| I | rational R | best rational | binary R | best binary |
|---|---:|---:|---:|---:|
| 4,5,6,8,9,10 | 23 | 23 | 23 | 22 |
| 4,5,6,8,9,11 | 24 | 23 | 24 | 23 |
| 4,5,6,8,9,10,11,12 | 30 | 29 | 29 | 28 |

For the middle row the rational bound takes values 20,21,22,23
with multiplicities 216,1200,2064,1560. Even precomputing all
pairwise transfers to a fixed point before the first deletion leaves
the last two rational optima unchanged. Such a transfer adds
W_xy intersect W_xz to W_yz while keeping x, and preserves the matrix
span by taking differences. Iteration terminates by finite dimension.

Nevertheless, for this word the **same** order 0,1,...,6 over GF(2)
already gives a lower bound at least |I| on every one of the 4,095
nonempty subsets of its twelve internal cuts. Binary rank bounds
rational rank from below by an odd minor. Thus the example does not
refute the proposed sufficient condition for the square bound.

## Eliminate several rows together

The following statements hold over any field and for arbitrary
edge spaces of row vectors on n ≥ 2 vertices. Write M for the
current matrix span. Choose an ordered partition into blocks, with
an internal order for each block. For each block B do the following.

1. Add the dimension of the projection of M onto all rows in B together.
2. Delete its vertices in the given internal order using the previous
   update W_yz ← W_yz + (W_xy intersect W_xz) when deleting x.
   Do not count the individual row gains again.

The output is at most R and cannot decrease when consecutive blocks
are merged without changing the vertex order.

Indeed the residual span after a deletion embeds in the preceding
span with zero in the deleted row, by the transfer identity. After
deleting B it therefore embeds in the kernel of projection onto B.
Rank-nullity gives the bound. For consecutive blocks B,C the joint
projection dimension is the B gain plus the dimension on C from the
full kernel of projection onto B. This kernel contains the residual
span used for the separate C gain. The updates after both blocks
are identical, proving monotonicity.

For B={x,y} put U=sum_(z outside B) W_xz and V=sum_(z outside B) W_yz,
and put C=W_xy. The gain has the local formula

    dim U + dim V + dim C − dim(U intersect V intersect C).

The two-row image is the sum of U × V and the pairs (f,−f) with
f in C. Their intersection has precisely the subtracted dimension.

For the middle row of the table, take blocks (0,1),(2,6),(3,4),(5).
For the last row take (0,3),(2,6),(1,4),(5). These give the exact
rational values 24 and 30 respectively.

## A guarantee independent of the edge spaces

Fix positive block sizes b_1,...,b_k of sum n. There is a block order
and assignment of states to blocks whose bound is at least

    (R/2) (1 + sum_j b_j(b_j−1) / (n(n−1))).             (1)

More precisely the bound holds in expectation for a uniform random
assignment to labelled blocks of the prescribed sizes followed by a
uniform random ordering of the blocks. Internal orders can be arbitrary.

Choose a basis of R matrices from individual edges, then fix a partition
of the vertices. In a full-rank minor of the flattened basis columns,
group coordinate rows by the block of their output vertex. Laplace
expansion by these groups has a nonzero term. It assigns each basis
column to one incident block so that the assigned columns have independent
projections within each block. This assignment precedes the ordering.

An internal edge column is always present when its block is reached.
A crossing column is still present if its assigned block comes first
among its two endpoint blocks. This follows because the updates retain
all spaces on surviving edges. Count just these columns in each projected
gain. If h basis columns are internal, averaging a block order and its
reverse already gives at least h+(R−h)/2. Under the random assignment
each basis edge is internal with probability sum_j b_j(b_j−1)/(n(n−1)).
This proves (1). In particular for individual vertices the better of any
order and its reverse captures at least half the rank. This relative
guarantee alone need not reach the required subset size.

## Reproduction

Run [the checker](check-order-gap.py) with
`python notes/check-order-gap.py` from the repository root. It uses
the adjacent BFS and binary elimination helpers. BFS keeps ties to
check uniqueness. Rational calculations use exact fractions and
reduced row bases. To compute an intersection of A and B, reduce
the span of (a,a) and (b,0) and take the second halves of rows with
zero first half. The two-row formula is checked against direct row
projection. The counterexample is a finite computer-assisted result.
The block bounds are paper proofs, without proof-assistant formalization.
No priority claim is made. It remains open here whether suitable
elimination bounds always reach |I| on all subsets of some shortest
reset word. No improved general reset threshold follows.
