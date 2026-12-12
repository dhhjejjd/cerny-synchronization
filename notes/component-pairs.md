# Localizing chronological pair relations

Use n >= 3 states and one orientation of each pair matrix

    R_xy = (e_x - e_y) 1_(Q minus D_xy)^t.

Each D_xy is proper and contains x,y. The exceptional graph G consists
of pairs with |D_xy| > 2, in a time order in which no earlier pair is
contained in any later set. Every other pair is a default.

**Theorem.** All matrices are rationally independent if each component
of G either has at most one cycle or has a vertex cover of size at most
two. In particular this allows arbitrarily many triangles sharing an
edge, and complete bipartite graphs with one part of size two.

The proof gives a second test using the sets themselves. It relies on
a cancellation that allows us to work on one component even though
default coefficients between components may be nonzero.

## Component cancellation

For a relation write a_xy = -a_yx for its coefficients and c_x for
their outgoing sum at x. As in the [chronological proof](chronological-pairs.md),
a zero c_x forces a zero row of coefficients. The graph H of nonzero
exceptional coefficients on active vertices (c_x nonzero) has minimum
degree two. In time order the normalized outgoing H coefficients
p_xy = a_xy/c_x are 1 minus the sum of earlier p_xw with y in D_xw.
In particular the first two are 1.

Take just one connected component C of H. All nonzero crossing terms
are defaults. Use the equivalent column equation

    sum_(y with z in D_xy) a_xy = c_x.

In fact the [weighted cut identity](bridge-pairs.md) immediately gives
sum_(x in C) c_x = 0 since no exceptional support edge leaves C.
Thus the total signed flow out of C is zero. Summing the displayed
equation over C (internal pairs cancel) at any z **inside** C leaves exactly the crossing
defaults at z, proving

    sum_(y outside C) a_zy = 0,     sum_(y in C) a_zy = c_z.    (1)

Consequently a relation restricts to C with unchanged row sums and
sets intersected with C. A restricted set can equal C, so properness
must be checked whenever needed. Minimum degree was proved before
restriction.

A cycle component is impossible. At each vertex both outgoing H
coefficients equal c_x, so the cycle is even. Summing the restricted
column equations gives |D_e intersect C| + |D_f intersect C| = |C|+2
for the two incident edges. The last-large-edge argument of the
[cycle proof](chronological-pairs.md#proof) now applies to this single
cycle. It needs only these sizes and chronological exclusion.

## Two covering vertices

Suppose u,v cover the edges of C. A single covering vertex is
impossible by minimum degree. Every x outside the cover has exactly
the two neighbors u,v. By (1) its internal defaults sum to -c_x.
For a default xz inside C,

    a_xz / c_x = 1 - [z in D_xu] - [z in D_xv].

Some default must therefore have z in both sets. Such a z also lies
outside the cover. Choose x with xu latest among all edges from u
to vertices outside the cover. Then uz is earlier and contained in
D_xu, a contradiction. The cover property passes to subgraphs,
which proves the theorem together with the cycle case.

## An overlap test

Keep a graph E known to contain H, initially G. In a component B of E
and at x in B, let t(z) count incident E sets at x containing z.
Skip x if any E neighbor y has t(y) >= 3. Otherwise compute

    K = sum_(z in B with xz originally default) max(0,t(z)-1).

If x is active, every outgoing H coefficient normalized at x is 1.
Indeed at a neighbor its own set is counted and at most one other set
can contribute, so induction gives 1 or 0, with 0 excluded on H.
Writing d for its H degree, (1) requires the internal normalized
defaults to sum to 1-d. Each such default contributes 1 minus the
number of incident H sets containing its opposite endpoint. Hence

    2 <= d <= 1 + K.

Delete the whole star when K=0. When K=1 the two surviving H edges
at an active x must both contain the unique duplicated default point.
Delete every incident edge omitting that point. Counts are upper
bounds taken in B even when the true component C is smaller.
Keep the original default list fixed throughout.

Iterate these deletions with [bridge pruning](bridge-pairs.md) and
removal of components satisfying the theorem. If no edges remain,
there is no relation. As before, deleting k vertices first and then
succeeding bounds nullity by k, by imposing c_x=0 there.

## Reproduction

Run [the Python check](check-component-pairs.py) from the repository
root with `python notes/check-component-pairs.py`. It extends the
[previous sample](chronological-pairs.md) through n=12 using the same
random stream, first maximizing pair and at most two shortest words
per input. Counts refer to words. Columns add the tests cumulatively.

| n | words | bridges | two-cover | overlap |
|---|---:|---:|---:|---:|
| 6 | 2766 | 2725 | 2753 | 2766 |
| 7 | 3090 | 3029 | 3067 | 3090 |
| 8 | 3430 | 3367 | 3403 | 3430 |
| 9 | 3574 | 3507 | 3539 | 3574 |
| 10 | 3664 | 3622 | 3650 | 3664 |
| 11 | 3827 | 3779 | 3806 | 3827 |
| 12 | 3871 | 3834 | 3862 | 3870 |

All 24222 words pass a separate scalar rank check modulo 1000003.
The overlap test covers all 16524 words of the earlier sample.

The check prints the lone residual word, (100)^5 followed by 1.
For this input first delete edges whose triangular coefficient is
zero at either endpoint, computing the recursion on the original
ordered star. This is valid since each coefficient is that multiplier
times c_x. At vertex 0 the neighbors 10,8,11,2,3 give multipliers
1,1,0,-1,0. Rerunning the graph tests after zero deletions empties
the graph. Thus the combined procedure certifies all sampled words.

## A limit of the test

Use the Petersen graph on 0 through 9 with an extra state 10. For
each i modulo five let P_i={i,i+5}. Take first the outer cycle
(step one) and inner cycle (step two), assigning the union of the
two endpoint groups to each edge. Every pair of groups occurs once.
Finish with the five matching edges P_i, assigning P_i union {10}.
This satisfies chronological exclusion. At every vertex the matching
neighbor belongs to three incident sets, and the multipliers are
1,1,-1. All 15 edges survive even with zero deletions. Nevertheless
the outer odd cycle forces alternating c values to vanish, and the
matching propagates zero to the inner cycle. The code independently
checks full matrix rank 55 modulo 1000003.

This is an abstract ordered assignment. Realizability by tight cuts
is not asserted. The results are paper proofs with finite checks and
no proof-assistant formalization. Neither general fixed completion
nor joint assignment of non-tight cuts is resolved here.
