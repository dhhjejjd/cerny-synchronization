# Triangular representatives for the entire tight segment

Consider a shortest reset word of length L on n states. Work on the
sum-zero space V over the rationals or GF(2). Use the prefix image S_i,
prefix image space U_i of differences on S_i and suffix transformation
T_i after i letters. Write B_i for the space of functions constant on
its fibres modulo constants. The [enlarged spaces](eleven-slots.md) are

    A_i = U_i ⊗ B_i,    C_i = U_i ⊗ (B_i + B_(i+1))   (1 ≤ i < L),
    C_0 = V ⊗ B_1.

Call an internal position h [tight](tight-pairs.md) if some pair in
S_h has minimum merging length L−h. Fix any such pair per tight
position. Write H for the tight positions. Their number is unrestricted
in the argument below. The selected pairs are distinct by their distances.

**Theorem.** For any subset K of H and any other internal position i,

    dim (A_i + sum_(h in K) C_h) ≥ (|S_i|−1) dim B_i + |K|.

More generally replace A_i on both sides by the sum of ordinary spaces
from any chain of nested prefix images outside K, using the dimension
of that sum on the right. This removes the outside-row loss of the
[ordinary single-cut bound](row-reserve.md) when the tight cuts can
use one more suffix. We give a joint bound for arbitrary families below.

## A triangular minor

Choose a total order of the states. At h orient the selected pair
(x,y) with x later than y in this order. Let f(t,x) be the indicator
of the complement of the T_t fibre through x. Set

    R_h = (e_x − e_y) ⊗ (f(h+1,x) − f(h,x))  in C_h,
    l_h(M) = (M(e_y − e_x))_x.

These are well-defined on V. The two endpoints coincide under T_h
and separate under T_(h+1) since that suffix is too short to merge
them. Thus l_h(R_h)=1.

Sort positions by decreasing x and within each x chronologically.
For an earlier test and a later matrix the entry vanishes. If the
output state of the earlier test is larger, the matrix has no such
output row. For equal x the earlier pair is separated by **both**
suffixes used in the later matrix by minimum merging length. Both
indicators take value one at the earlier partner and zero at x.
Their difference cancels. Hence the test matrix is unit lower
triangular, including on every principal sublist.

Let F_K collect the tests in K. For any matrix space M the span of
the R_h in K meets M intersect ker F_K trivially. Consequently

    dim (M + sum_(h in K) C_h) ≥ |K| + dim M − rank F_K(M).      (1)

Here rank F_K(M) means the dimension of the image. For the single
cut choose an order beginning with S_i. When x is outside S_i the
test sees a zero row, and otherwise y also belongs to S_i so B_i
annihilates e_y−e_x. All tests vanish on A_i. Nested sets can all
be initial segments of one order, proving the theorem.

## Several cuts, with no nesting assumption

For a family J of non-tight positions let M be the sum of their
ordinary spaces. More generally M may use the enlarged spaces, and
may include C_0. Formula (1) holds unchanged. With ordinary spaces
only, a test at (x,y) can be nonzero only if some S_i contains x
and T_i separates x,y. In particular orient by increasing number
of memberships in the S_i along the direction from x to y
(put states with more memberships earlier in the state order).
Comparable membership sets cost nothing. Only edges joining
incomparable sets can contribute to the loss.

Another consequence removes the subtraction in the earlier
[common-set bound](multi-reserve.md). For any state set X take
w_i = max(0, |S_i intersect X|−1). For each k ≥ 1 let r_k be the
rank of all indicators of T_i fibres disjoint from X for i in J
with w_i ≥ k. Then

    dim (sum_(i in J) A_i + sum_(h in K) C_h) ≥ |K| + sum_k r_k.

Indeed choose X first. For each listed indicator take all differences
on S_i intersect X as outputs. These tensors pass every test with
value zero. Greedily retaining independent indicators in decreasing
weight order gives sum_k r_k independent matrices, since the
indicators vanish on X and thus remain independent modulo constants
when X is nonempty. For empty X the bound is immediate.

## A sufficient test for the square bound

For each non-tight internal i assign the score (|S_i|−1) dim B_i.
For zero use the score

    max((s−1)b, (n−1)b−|H|),

where s is the largest T_1 fibre size and b = dim B_1. The first
term follows by putting such a fibre first and taking differences
inside it times B_1. The second follows directly from (1) on C_0.

If the scores in increasing order are at least 1,2,3,... respectively,
then L ≤ (n−1)². In a selection with p scored positions the largest
score is at least p when p is positive. Use the corresponding bound
together with the selected tight positions. For p zero use the
triangular minor alone. Thus all dimension inequalities hold and
[Rado's theorem](shortest-cuts.md) on rank-one bases applies. The
order can vary between selections for these dimension inequalities.
This argument does not prescribe one fixed list of tight matrices
that works for all selections.

For a fixed order one can instead force the singleton lists R_h
and solve the remaining independent representative problem by
linear matroid intersection. This tests the exact quotient by
their span. Formula (1) gives a lower bound in that quotient.

## Verification and limits

Run [check-triangular-reserve.py](check-triangular-reserve.py) with
Python 3.10 or later, assertions enabled. It uses the existing
[pair distances](check-tight-pairs.py) and
[exchange routine](check-separated-pairs.py). Binary coordinates
evaluate covectors on e_j−e_0. The checks verify triangularity,
the joint inequality on the full non-tight list and all its subsets
when that list has at most six members, and the zero loss for initial
segments. Binary independence lifts to the rationals by integer minors.

The sampling protocol uses seed 732, 3,000 inputs per size and at
most two shortest words per input. The two score columns respectively
omit and include position zero. The final column forces the triangular
choices in natural state order and checks independent representatives
for **all L positions**, allowing both suffixes on other internal cuts.

| n | words | internal scores | scores with zero | fixed tight choices |
|---|---:|---:|---:|---:|
| 6 | 2766 | 2356 | 2064 | 2766 |
| 7 | 3090 | 2573 | 2349 | 3090 |
| 8 | 3430 | 2951 | 2724 | 3430 |
| 9 | 3574 | 3159 | 2979 | 3574 |
| 10 | 3664 | 3365 | 3239 | 3664 |

The full exchange check also passes on the classical words at
n = 5,8,13 and on both [delay examples](delay-obstruction.md) at
n = 20,76. For each we checked natural order and each distinct order
putting a non-tight image first, preserving natural order in both
parts. The respective order counts are 5,18,61,4,21. Neither score
test certifies these five words. The finite checks give no universal
guarantee for the quotient. The argument is a paper proof without
proof assistant formalization. The general Černý bound remains open here.
