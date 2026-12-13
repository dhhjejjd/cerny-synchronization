# Skipped mixed orders and the sizes charged at each transfer

Let p be prime, a ≥ 1, B ≥ 2 coprime to p, and n=p^a B. Choose
a nonempty subset I of {1,...,a}, with s elements. Consider the
following set of frequency orders:

    T(I) = {p^i d : i in I, d divides B, d > 1}.

For prime B=q these are simply the orders p^i q at the chosen
levels. The indices need not be consecutive. A mask misses an order
when its Fourier coefficients at all primitive frequencies of that
order vanish.

## Exact size theorem

Put A=p^s. A binary mask of size k on Z/n missing all of T(I)
exists **if and only if** both k and n−k are nonnegative integer
combinations of A and B. In particular exactly (A−1)(B−1) sizes
force detection of at least one order in T(I).

**Necessity.** We prove the mass assertion for any nonnegative
integer array on the CRT coordinates Z/(p^a) and Z/B. Fold the
first coordinate one digit at a time, from a down to 1. At an
unselected index i simply sum the p children of each residue
modulo p^(i−1). All lower-order evaluations are preserved.

At a selected i, for each parent x form the matrix on its p children
and the B columns. This matrix is additive in child and column.
Indeed subtract any two columns as functions of the first coordinate.
The difference has zero primitive p^i coefficients, since at each
such frequency the dependence on the second coordinate is constant
by the missing orders. Hence the difference factors modulo p^(i−1).
This gives the same column differences in every child.

In each matrix subtract the minimum of each row from all entries in
that row. The remaining rows are identical and nonnegative. Keep one
copy for the parent. Thus the current mass is B times a nonnegative
integer plus p times the new mass. All required lower mixed zeros
persist: the discarded row constants have no nonconstant column
frequencies, and the ordinary fold of the remainder is p times
the retained array. Iteration gives k = Bu + p^s v with u,v ≥ 0.
Apply the same argument to the binary complement.

**Sufficiency.** Choose 0 ≤ u < A so that k = Bu + Av with v ≥ 0,
by reducing the first coefficient modulo A. Put N=n/(AB).
If u>0, the corresponding reduced coefficient for n−k is A−u,
so v ≤ (N−1)B. For u=0 we have v ≤ NB.

Use the unselected base-p digits as a selector with N settings.
In one setting, if u>0, select u of the A patterns of the selected
digits and take every column. This contributes Bu points. In the
remaining settings choose v distinct pairs of setting and column,
including every selected-digit pattern in each. This contributes
Av. The first part has no mixed frequencies. The second part is
independent of each selected digit. Summation over digit i (place
value p^(i−1)) cancels any character with first-coordinate order
p^i. The parts are disjoint, proving the assertion for binary masks.

In class Bu modulo A the first representable integer is Bu for
0 ≤ u < A. The resulting gaps number (A−1)(B−1)/2 by summing the
floors of Bu/A. For N ≥ 2 the gaps and their complements are disjoint
since every gap is below AB. For N=1, a gap k=Bu−Ah with h>0 has
complement B(A−u)+Ah, so disjointness still holds. This proves the
count, including the endpoint case I={1,...,a}.

## A budget with gaps

Assume a synchronizing complete automaton on Z/n with the two reflection
letters whose offsets differ by a unit. Suppose its active orders
are exactly T(I), meaning the union of nonconstant Fourier orders of
the letter indegree imbalances. Define

    j = max I,   m = p^j B,   F = (p^s−1)(B−1),
    R = (B−1) sum_{i in I} φ(p^i),    E = m−R−2.

Then the reset threshold is bounded by

    (n−1)² − (F−1)(n−m+1) + (n−F−1)E.                     (1)

Indeed R is the initial dimension in the [transfer graph](transfer-layers.md).
A target detecting any active order expands in at most m−1 steps.
For either sign, its correlation with a detecting imbalance modulo m
is nonzero and has zero row and column sums in the p^j by B grid.
It has at least two positive entries, so m−1 consecutive offsets
suffice including the letter cost. The transfer lemma charges at most
n−1−R additional steps for any other target, giving n+E. Starting
with an inverse collision, the size theorem saves n−m+1 at F−1
remaining sizes and gives (1) by charging all other sizes as well.

For fixed p,B,I this proves the square for all sufficiently large a
whenever F−1 > E. For example, with B=q prime and I={1,3}, the
coefficient F−1−E is (p−2)(q−1)−p³+1. For p=3,q=29 the square
follows for every a ≥ 7. The slack at a=7 is 2,185, while the
formula exceeds the square by 82,379 at a=6. A negative slack does
not imply a violation of the conjecture. For p=3,B=11,I={1,3,4}
and a=5 the slack is 102,409.

These activity patterns are realizable. For each requested order d
use the periodic imbalance obtained from the product of (1−X^(d/r))
over distinct primes r dividing d, reduced modulo X^d−1. The subset
sums of the exponents are distinct modulo d, so adding one to the
coefficients gives valid indegrees. This detects exactly order d.
Include the two reflections −x and 1−x and the swap (0 1). Conjugate
swaps give all adjacent transpositions, allowing any pair to reach
a collision.

## Charging each layer separately

More generally let J_i be the transfer layers and r_i their dimensions,
and let c bound the cost at level zero. For i ≥ 1 take I_i to contain
each index whose entire mixed list occurs in the union of layers
strictly before i. Put A_i=p^|I_i|, using 1 for an empty list.
Let D_i be the product of the primes underlying all prime-power
orders in that union, once for each order. Count as N_i the integers
2 ≤ k < n satisfying

* D_i divides k,
* k and n−k are both nonnegative combinations of A_i and B.

Then the threshold is at most

    1 + (n−2)c + sum_{i≥1} r_i N_i.

A target first detected at level i or later misses all earlier orders.
Distinct prime-power cyclotomic factors of its mask polynomial give
the divisibility condition at one. The size theorem gives the other
condition. Each size occurs at most once, and the transfer lemma
charges r_i only to these eligible sizes. We claim only necessity
when the layer union includes additional orders beyond T(I_i).

For the [degree 135 example](transfer-layers.md) the layers are
{15}, {5,45}, {9,135}, {3,27}. Here p=3, B=5, c=14. The three
pairs (A_i,D_i) are (3,1), (9,5), (27,15), giving N_i = 126,26,8.
The estimate becomes 1+133·14+126·28+26·78+8·20 = 7,579.
The earlier single budget gave 17,746. Neither is an exact threshold.

## Verification and scope

Run [the checker](check-skipped-levels.py) with Python 3.10+. It
checks 14,352 constructed witnesses by exact primitive-order energies,
exhausts the masks in two degree-12 settings and recomputes the
numerical budgets. The [graph checker](check-transfer-layers.py)
independently computes the layers of the degree-135 example. These
finite tests do not formalize the proof. No priority claim is made.
The size obstruction is exact for the specified frequency lists,
but the costs charged to eligible sizes can still be too large.
The unrestricted two-reflection problem remains open here.
