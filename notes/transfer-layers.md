# Transferring through successive frequency layers

Let a complete synchronizing automaton on Z/n contain two reflections
whose offsets differ by a unit. The other letters are arbitrary.
Write h_f for the indegrees of f minus one. An order d>1 dividing n
is active if some letter imbalance h_f detects it, meaning a nonzero
coefficient at a primitive frequency of order d.

**Theorem.** Let m=AB be a proper divisor of n, where A and B are
coprime odd integers greater than one. Suppose

* every active order divides m, and
* every divisor of m dividing neither A nor B is active.

Then the reset threshold is at most (n−1)². In fact, putting
F=(A−1)(B−1), an upper bound is

    (n−1)² − (F−1)(n−m) + (n−F−1)(A+B−3).

For example take n=p^a q with distinct odd primes p,q. For any
1 ≤ j < a this covers activity of all orders pq,p²q,...,p^j q
with no active orders outside the divisors of p^j q. In particular
**only pq active** is covered for every a ≥ 2. The multiplier n/m
can have new prime factors or repeat old ones.

The underlying layer estimate below works for any n. It iterates the
[one-letter transfer](transfer-p2q.md) and avoids paying for the
same set of frequencies at several steps.

## A directed graph and a length bound

Let E_d be the real Fourier space of exact order d, of dimension φ(d).
Write f_* for pushforward (sum over each fibre). On nonconstant orders
draw d → e if some f_* E_d has nonzero orthogonal projection on E_e.
Let J_0 be the active orders and J_i the orders at directed distance
i from J_0. Write r_i = sum of φ(d) over J_i.

Every order is reached. The sum of reached spaces is invariant under
pushforward since the sum of entries is preserved. It contains every
word imbalance by h_(wf) = f_* h_w + h_f. A reset has imbalance n
times a point mass minus one, with every nonconstant order present.
Consequently sum r_i = n−1.

For a nonempty proper target S let its level be the first i where
its indicator detects an order in J_i. Suppose level-zero targets
expand by inverse image within c letters. Then every level-i target
expands within

    c + r_1 + ... + r_i.                                     (1)

Indeed, for i>0 choose a detected e in J_i and an edge d → e with
d in J_(i−1), witnessed by a letter f and v in E_d. For either sign
consider the correlation

    b(j) = sum_y (f_*v)(y) 1_S(±y+j).

It is nonzero since the rational indicator detects the whole primitive
orbit of e. Its support is contained in J_i: the indicator misses all
earlier layers and f_*v cannot reach a later layer in one step. Hence
at most r_i individual frequencies occur. Any r_i consecutive offsets
include a nonzero entry by Vandermonde evaluation on distinct roots.

Rescale the two reflection offsets to differ by one. Alternating
reflections through length r_i−1 give r_i consecutive offsets of a
common sign, using rotations for odd r_i and reflections for even r_i.
Take the corresponding placement g at a nonzero entry. Pulling S back
by f followed by g costs at most r_i. Its size stays fixed, since h_f
has only active orders and the placed target misses them all. Its
indicator now pairs nontrivially with v and thus has level at most
i−1. Induction by prepending words proves (1), even when intermediate
levels are skipped. The vector v is a test of this actual pullback
and need not be a word imbalance.

## Initial cost and the number of forced sizes

Under the theorem hypotheses all imbalances have period dividing m.
Any level-zero target expands within m: the correlation with a
detecting letter over m offsets is nonzero and has mean zero. Both
signs work as the supported primitive orbits are complete. Write
u=A+B−1 so F=m−u. The mixed orders contribute exactly F dimensions
by counting m-th roots outside the union of A-th and B-th roots.

If r_0>F, equation (1) gives cost at most m+n−1−(F+1)=n+u−2.
If r_0=F, all imbalances have only mixed orders. The nonzero gain
correlation modulo m has zero row and column sums in the A by B
grid. It has at least two positive entries: if only one row contains
a positive entry, the others vanish and then so does that row.
Thus m−1 consecutive offsets suffice and c=m−1. This gives the
same n+u−2 bound, including the letter in the placement cost.

A positive-level target misses all mixed orders. Fold its indicator
into counts modulo m. This preserves evaluations at m-th roots.
The resulting array on the two independent coordinates is additive
by Fourier inversion. It is a sum of nonnegative integer row and
column terms: take differences from a minimum cell and put the
minimum into one summand. Its total therefore belongs to

    {Ax+By : x,y nonnegative integers}.

The complement obeys the same condition. In residue class Ai modulo B
for 0 ≤ i < B the smallest representable integer is Ai. Summing
floor(Ai/B) gives F/2 positive gaps because the remainders permute
all residues. Every gap is below m. Since n ≥ 2m the gaps and their
reflections k ↦ n−k are disjoint. This forces level zero at F sizes,
including size one.

## Budget

Use one inverse collision step from a singleton. Charge all sizes
2 through n−1 even if skipped. At F−1 forced sizes save at least
n−m against the baseline n, and at the remaining n−F−1 sizes allow
u−2 extra. Prepending expansions yields the displayed upper bound.

It suffices to check (F−1)(n−m) ≥ (n−F−1)(u−2). The left side has
larger slope since F−1>u−2 for distinct odd A,B ≥ 3. At n=2m
the difference is

    m² − (2u−1)m − (u−1)(u−2).

This is positive when m ≥ 5u/2 since (5/2)²−2(5/2)−1>0.
With A<B the ratio AB/(A+B−1) increases in both variables, so
only (3,5) and (3,7) remain, giving differences 0 and 28 respectively.

## Checks and limits

Run [the checker](check-transfer-layers.py) with Python 3.10+.
It checks 6,018 budget triples and computes the entire graph by
integer Fourier energies on cyclic orbits for two synchronizing
examples, verifying all pairs merge. In degree 5·3^a use reflections
−x and 1−x, a letter mapping 3 to 0 and 5 to 8 in each successive
block of length 15 and fixing the rest, and permutations exchanging
adjacent ternary digits modulo 3^a while preserving the residue modulo 5.

| n | successive layers | dimensions |
|---|---|---|
| 45 | {15}, {5,45}, {9}, {3} | 8,28,6,2 |
| 135 | {15}, {5,45}, {9,135}, {3,27} | 8,28,78,20 |

These are finite checks without proof-assistant formalization.
The argument builds on the [earlier size count](residual-p2q.md)
and the reflection placement method in the [semiprime note](semiprime-reflections.md).
No priority claim is made. Missing mixed orders inside the proposed
block or activity outside it can invalidate this budget. The general
two-reflection problem and the Černý conjecture remain open here.
