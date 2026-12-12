# Reserving a cut space alongside the tight terminal segment

For a shortest reset word of length L on n states let S_i be the image
of the prefix of length i, T_i the remaining suffix map and B_i its
fibre containing S_i. Write s_i = |S_i|, b_i = |im T_i|−1. We use
internal cuts and the [cut spaces](shortest-cuts.md) A_i, of dimension
D_i = (s_i−1)b_i. A cut is tight when some pair in S_i needs L−i
steps to merge. The [pair distance argument](tight-pairs.md) shows
that the tight cuts form a terminal segment H. At each j in H choose
any witnessing pair e_j. A later suffix separates every earlier
chosen pair, so the edges e_j are distinct.

## Joint rank bound

For any non-tight cut i and any H' contained in H,

    dim(A_i + sum_(j in H') A_j) ≥ |H'| + max(0,D_i − (n−s_i)).  (1)

One can replace n−s_i by an exact local loss l_i defined below using
the full H. The bound holds over GF(2) and over the rationals.

This bound does not subtract the number of tight edges internal to
S_i. There may be quadratically many such edges. Their independence
survives restriction to inputs supported in S_i.

## Proof

Use the [zero-diagonal lift](forest-cuts.md). A_i consists of sums of
prefix differences times exterior fibre indicators. Its matrices have
output supported on S_i and vanish on the sum-zero input space V(S_i)
supported there. Restriction from these full matrices to the ambient
sum-zero space is faithful, including for sums across cuts.

Fix X=S_i. Split H' into edges inside X and edges with at least one
endpoint outside. Work first over GF(2).

* For each inside edge at j, restrict the partition of T_j to X.
  This partition has at least two blocks. Indeed i precedes j, and
  T_j constant on S_i would allow deleting the intervening letters.
  The restricted partitions still separate every earlier inside edge.
  Apply [independent representatives for separated pairs](separated-pairs.md)
  on X. The chosen exterior blocks lift to actual exterior fibres on Q
  because the edge endpoints lie in X. The representatives remain
  independent on V(X), where A_i vanishes. They add one dimension per
  inside edge to A_i, all within the rows of X.
* For each other edge j with endpoints x,y take the specific matrix
  (e_x−e_y) 1_(Q minus B_j)^t and keep just its rows outside X.
  This projection kills both A_i and the inside representatives.
  Define l_i as the nullity of this list of projected columns
  (flattened matrices), using all edges of H that touch the outside, not only H'.
  Passing to a sublist cannot increase nullity.

Thus the dimension is at least |H'|+D_i−l_i. Independently the whole
tight segment admits independent representatives, giving the maximum
with |H'|. These are lower bounds for rational rank as well, by
integer minors of the original generating matrices.

## Computing the loss on vertices

The relations of the projected list obey one row equation at each
outside vertex x. Order its incident tight edges by time, with opposite
endpoints z_j. In this paragraph indices are local. The equation is

    sum_j a_j 1_(B_j) = c 1_Q,    c = sum_j a_j.

At z_j every later incident block vanishes, since its suffix separates
the earlier edge and its block contains x. Therefore

    a_j = c − sum_(h<j) a_h 1_(B_h)(z_j).

For c=0 all coefficients vanish. Each outside vertex contributes
at most one parameter and every projected edge touches such a vertex.
This proves l_i ≤ n−s_i and hence (1).

For an exact computation set c=1 at each vertex separately and verify
the resulting row on all states. If it fails, that vertex has only
the zero solution. Otherwise its coefficient pattern can be scaled by
one binary variable. For each edge with both endpoints outside X equate
its two local coefficients. Edges crossing into X have no second
equation. These constraints give exactly the projected kernel, as every
consistent collection defines the edge coefficients uniquely and vice
versa. A zero pattern entry need not tie two vertex variables together,
so counting connected components of the original graph would be unsafe.

## A sufficient test and a constraint on failure

Put q_i = max(0,D_i−l_i) for every non-tight cut. The simpler choice
max(0,D_i−n+s_i) is also valid. For any collection J of non-tight cuts,
sort its values increasingly. If the k-th value is at least k for
every k starting at one, then J and **all** of H simultaneously admit
independent representatives.

Indeed in any subcollection with p ≥ 1 non-tight cuts, some one of them has value at least p. Apply (1)
with the corresponding refinement and the tight cuts in the
subcollection. The case p=0 follows from separated pairs. These are
all the inequalities in Rado's theorem as used in the cut question.

In particular every deficient set must contain p ≥ 1 non-tight cuts
and each of them must satisfy

    (s_i−1)b_i < p + l_i ≤ p + n−s_i.

This is a necessary constraint requiring no optimization over elimination
orders. For example, any number p of non-tight cuts whose individual
dimensions are at least p+n−s_i can be added together to the full
tight segment. The argument uses only one non-tight space at a time
in each inequality, so it can underestimate contributions from several
such spaces.

## Finite checks

Run [the Python verifier](check-row-reserve.py) with
`python notes/check-row-reserve.py`. It uses the earlier BFS and
pair-distance helpers and picks the first maximizing pair. It checks
the local calculation against direct binary projection at every
non-tight cut. For comparison it also tests the fixed full tight
matrices used in the outside calculation, now without deleting rows.
When their span M has dimension |H|, dim(M+A_i)−|H| is another
valid value for the sorted test, by projection modulo M. This was
checked separately on every tested word. The theorem does not assume
this fixed choice works.

Entries count words whose **whole list** passes the indicated test.
The sample protocol is the one in [the earlier note](tight-pairs.md).

| n | words | all tight | size only | local loss | fixed quotient |
|---|---:|---:|---:|---:|---:|
| 2 | 6 | 6 | 6 | 6 | 6 |
| 3 | 354 | 354 | 354 | 354 | 354 |
| 4 | 36900 | 35124 | 36708 | 36900 | 36900 |
| 6 | 2766 | 576 | 1583 | 2355 | 2356 |
| 7 | 3090 | 364 | 1590 | 2573 | 2573 |
| 8 | 3430 | 243 | 1770 | 2951 | 2951 |
| 9 | 3574 | 122 | 1906 | 3159 | 3159 |
| 10 | 3664 | 68 | 2219 | 3365 | 3365 |

The first three rows exhaust unordered pairs of distinct labelled
transformations and all shortest words. The rest use 3,000 inputs
per size and at most two shortest words per input. The local test
certified 14,403 of 16,524 sampled words. Failure of this sufficient
test is not failure of the dimension inequalities.

On the classical word at n=30, the program finds 435 tight cuts and
405 others. Scanning values in increasing order and accepting whenever
the next threshold is met admits 210 additional cuts with local loss,
for 645 in total. The [chain construction](chain-cuts.md) covers all
840 on that family. The purpose here is a bound requiring no interval
structure. The joint rank argument is a paper proof with finite checks,
without proof-assistant formalization or a priority claim. The general
square bound remains open.
