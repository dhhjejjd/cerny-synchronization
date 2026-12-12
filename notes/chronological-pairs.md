# Chronological exclusion and even cycles

The [ordered completion note](ordered-completion.md) proved independence
when the prescribed graph is a forest with at most one additional edge
and the possible cycle is odd. It also gave a dependent six-cycle on
seven states satisfying only local exclusion. Here we use the stronger
chronological exclusion available on shortest words. It rules out
all cycles as supports of degree two, including simultaneous even cycles.

## Statement

On n ≥ 3 states prescribe proper sets D_e containing both endpoints of
selected unordered pairs e. Require a time order of the selected pairs
such that

    e earlier than f  implies  e is not a subset of D_f.        (1)

Leave every other pair at its default D_xy={x,y}. Let G be the graph
of the exceptional pairs, those with |D_e|>2. Pairs already equal to
their defaults can be moved to the end. For each unordered pair take
one orientation of

    R_xy = (e_x − e_y) 1_(Q minus D_xy)^t.

All ranks below are rational. The zero-diagonal lift preserves
independence on the sum-zero space.

**Theorem.** If each connected component of G has at most one cycle
(that is, G is a pseudoforest), all n(n−1)/2 matrices are independent.
More generally let τ be the smallest number of vertices whose deletion
turns G into a pseudoforest. Then

    rank {R_xy} ≥ n(n−1)/2 − τ.                               (2)

The graph condition is on the exceptional pairs only. No acyclicity
is imposed on the full list of output pairs.

## Proof

Write a_xy = −a_yx for the signed coefficients of a matrix relation and
c_x = sum_y a_xy. As in the previous note, row x at column z gives

    sum_(y with z in D_xy) a_xy = c_x.                         (3)

The scalar vector determines the relation. Indeed at a fixed x process
the incident exceptional edges in time order and then the defaults.
Evaluate (3) at the current opposite endpoint. Every later incident
set excludes it by (1), so the current coefficient is determined.
In particular if c_x=0 every coefficient at x vanishes.

Suppose a relation is nonzero. Let A be its active vertices (c_x nonzero),
m=|A|, and H the graph on A of exceptional edges with nonzero coefficients.
Every nonzero coefficient has both ends in A.

**Minimum degree.** Each active vertex has at least two edges in H.
If x had none, (3) would require a default coefficient c_x at every
other vertex, giving c_x=(n−1)c_x. With a single nonzero exceptional
edge xy its coefficient is c_x by the recursion. At every point
outside D_xy equation (3) requires a default coefficient c_x, and
all other defaults have coefficient zero. This contradicts the row
sum since D_xy is proper. This step uses all of Q even if A is smaller.

**Cycle sizes.** Suppose H is a pseudoforest. Minimum degree two
makes each component a cycle. At x its first nonzero exceptional
coefficient is c_x. The second is either zero or c_x by (3), hence
also c_x. Thus c_y=−c_x along the cycles, which must all be even.

Write e,f for the two cycle edges at x, and h_e=|D_e intersect A|.
For z in A other than x, let r_z be the number of D_e,D_f containing z.
For either cycle neighbor r_z=1 by (3), since its own coefficient
is c_x and there are no other nonzero exceptional terms at x.
For every other z the signed coefficient divided by c_x equals
1−r_z. This follows from (3) for a default and holds also for a zero
exceptional coefficient, when (3) forces r_z=1.
Summing the normalized coefficients over A minus x gives

    1 = 2 + (m−1) − (h_e+h_f−2),
    h_e+h_f = m+2.                                             (4)

The two extra units in the first line account for the two cycle
neighbors. Consequently sizes alternate around every cycle, and
the edges with size at least m/2+1 contain a perfect matching on
each cycle.

**The last large edge.** Take the chronologically last edge g among
all edges of H of size at least m/2+1. Choose a perfect matching of
such edges containing g. This is possible by alternation, including
on cycles where the sizes are equal. Every other matching edge is
earlier. Its two endpoints cannot both be in D_g by (1), so

    m/2+1 ≤ h_g ≤ 2 + (m/2−1) = m/2+1.

There is equality. By (4) the entire cycle containing g has that
same size on every edge. Therefore every other edge of this cycle
is earlier than g. Removing g leaves an odd-length path between
two vertices in D_g. No path edge can have both endpoints in D_g.
On a cycle of length 2r this permits at most r vertices in D_g because
the two neighbors just inside the path are excluded and at most
r−2 of the remaining 2r−4 internal vertices can be taken. Yet equality
in the matching count requires r+1 vertices there. This is impossible.

Thus the active exceptional graph of every nonzero relation fails
to be a pseudoforest. For any deletion set Z as in (2), the map from
relations to the scalars c_x for x in Z is injective. Otherwise a
nonzero relation would have H contained in G minus Z. Rank-nullity
proves (2).

## Application to tight cuts

For any shortest reset word of length L take one pair needing exactly
L−i steps to merge at each tight internal cut i. Let D be the fibre
of the remaining suffix containing its prefix image. Every later
suffix is too short to merge this pair. This proves (1) for every
choice of the witnesses. Use defaults at all unchosen pairs.

If the resulting exceptional graph is a pseudoforest, the fixed
full exterior sums at all tight cuts extend simultaneously with
every default pair. Elementary matrices then complete the list
to a rational basis as in the [previous note](ordered-completion.md).
This goes beyond the forced cuts, without requiring an anchor state.
It still does not assign the non-tight cuts to remaining basis elements.

## Reproduction and limits

Run [the Python check](check-chronological-pairs.py) with
`python notes/check-chronological-pairs.py` from the repository root.
On a fixed four-cycle it enumerates proper sets of size at least three
at all four edges and tests whether an order exists by removing a
possible last edge repeatedly. There are 309 admissible assignments
at n=5 and 10,677 at n=6. All pass the scalar independence check.

For shortest words it chooses the first maximizing pair, checks (1),
computes τ by vertex deletion, and checks the full scalar system modulo
1,000,003. Full modular rank proves rational independence. The first
two rows exhaust unordered pairs of distinct labelled transformations.
The rest use [the earlier sample protocol](tight-pairs.md) with seed
732, 3,000 inputs per size and at most two shortest words per input.

| n | words | pseudoforest | of those, with an even cycle | max τ |
|---|---:|---:|---:|---:|
| 3 | 354 | 354 | 0 | 0 |
| 4 | 36900 | 36900 | 0 | 0 |
| 6 | 2766 | 2725 | 49 | 1 |
| 7 | 3090 | 3028 | 46 | 2 |
| 8 | 3430 | 3367 | 76 | 1 |
| 9 | 3574 | 3506 | 75 | 1 |
| 10 | 3664 | 3622 | 79 | 2 |

Of the 16,524 sampled words, 16,248 meet the sufficient graph condition.
The remaining 276 also passed direct scalar tests. These observations
do not settle independence in general. The proof is a paper argument
with finite checks, without proof-assistant formalization. No priority
claim is made. The outstanding case for this approach is an active
exceptional component with at least two cycles. The general square
bound remains open.
