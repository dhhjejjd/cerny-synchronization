# Two reflection letters in prime-power degree

**Theorem.** Let n = p^a with p prime and a ≥ 1. A synchronizing
complete deterministic automaton on Z/n containing the two letters
x ↦ A−x and x ↦ B−x, with A−B a unit, has reset threshold at most
(n−1)². All other letters are arbitrary.

We use the natural action on n vertices. The generating rotation is a
product of two letters, so counting it as one letter would change the
length problem. The proof combines the [averaging argument](semiprime-reflections.md)
with a refinement of partitions and a count of consecutive placements.

## Placements and expansion

Rescale coordinates so A−B = 1. For every L ≥ 1, words of length at most
L−1 realize L consecutive offsets x ↦ εx+i with a common sign. For
L = 2r+1 take rotations from −r to r. For L = 2r take reflections with
offsets B−r+1 through B+r, using alternating words of odd length through
2r−1. The same observation works modulo every divisor.

Write h_f(y) = |f⁻¹(y)|−1 for a letter f. An order d > 1 is active
if some h_f has a nonzero Fourier coefficient at that order. For rational
vectors the primitive frequencies of any one order occur together by
cyclotomic irreducibility. A vector factors modulo t dividing n precisely
when all its frequency orders divide t.

For a target S, the gain under the word f followed by a placement g_i
is the correlation

    C(i) = sum_y h_f(y) 1_S(εy+i).

It has mean zero. Its Fourier coefficients are products of those of
the two vectors, up to frequency reversal. Thus either sign works:
if S shares an active order, n placements give a positive gain at
total cost ≤ n. If all imbalances factor modulo d, the correlation
is d-periodic and the same argument costs ≤ d. If p does not divide
|S|, every nontrivial order occurs in its indicator: otherwise a
prime-power cyclotomic divisor of its mask polynomial would give
p dividing its value at 1.

A proper nonempty S of least period t has order t in its support,
since the divisors form a chain. Its centred translates span at least
φ(t) = t−t/p dimensions by Fourier diagonalization. Hence S expands within

    n + t/p − 1                                             (1)

steps. Indeed t placements of cost ≤ t−1 give centred columns averaging
to zero. Prepending letters grows their span by at least one dimension
per round until a column has nonzero sum. Stabilization inside the
zero-sum hyperplane is impossible since a reset maps each initial
column to a nonzero constant. This takes at most n−φ(t) rounds.
For the same prefix, averaging gives a positive sum for some placement.

Start by taking the inverse image of an output of indegree ≥ 2 in one
step. Each later starting size in [2,n−1] occurs at most once. We may
charge unused sizes their positive upper bounds. Set H = n/p−1 and
G = n−n/p−1, the counts of multiples and nonmultiples of p in that
interval. Then G ≥ H. Our remaining budget is n(G+H).

## Inactive top order

There is some active order since permutations alone cannot synchronize.
If n is inactive, all imbalances factor modulo n/p. At the G sizes
we pay at most n/p. At the H sizes (1) costs at most n+n/p−1.
Pair each expensive slot with a distinct cheap one: the sum is at most
2n because 2n/p ≤ n. This includes p = 2.

## Active top order with a gap

If all orders are active, every target expands within n. Otherwise let
m be the largest inactive order among p,...,n. All orders above m
are active. A target missed by the correlation test has period t ≤ m.
In particular it has size divisible by p.

**Some active order below m.** At any of the G sizes choose f with
an active order below m. For either sign, fold C by summing over
each residue class modulo m. The resulting vector is nonzero because
a shared lower frequency survives. It has mean zero and period dividing
m/p because order m is absent. A positive entry therefore occurs on
an entire class modulo m/p within Z/m. Among the n offsets at least
one positive C occurs in each of those p classes modulo m.

Take L = n−m+m/p consecutive placements. The omitted m−m/p consecutive
offsets cannot meet all p of those classes: their residues modulo m
omit a consecutive interval of length m/p, containing a representative
of every class modulo m/p. Thus a positive gain costs at most L,
including f. At the H sizes the cost is at most n+m/p−1, by the
ordinary correlation test or (1) for a missed target. Pairing works
again since m−m/p ≥ m/p−1.

**No active order below m.** All imbalances now sum to zero on every
class modulo m. Consider a missed target of least period t ≤ m.
We first find a word u of length ≤ m−t+1 taking two states equal
modulo m to states different modulo t.

Indeed, identify x and y at round j when their images agree modulo t
under every word of length at most j. Round zero has t blocks. Each
round refines the last by intersecting it with its pullbacks under
all letters. Until a class modulo m is split there are at most m
blocks. Stabilization before a split would give a congruence coarser
than or equal to reduction modulo m and finer than or equal to reduction
modulo t. Its blocks are unions of m-residue classes, so each block
has preimage of its own size under every letter. A reset cannot
preserve these sizes for a nontrivial partition. Thus every round
before and including the first split increases the block count,
giving the asserted length bound.

Take t placements v_j of cost ≤ t−1 modulo t. Their inverse images of
S separate any two different residues modulo t, by minimality of t.
Consequently at least one column

    F_j(y) = 1_S(v_j(u(y)))

does not factor modulo m. It shares an order above m with some h_f.
Fix that letter. Take L = n−m consecutive placements g_i of cost
≤ n−m−1, with sign prescribed by L. For the chosen column,

    R(i,j) = sum_y h_f(y) F_j(g_i(y))

is nonzero somewhere on the full cycle by Fourier correlation. Its
sum on each residue class of i modulo m is zero: summing F_j over
that class depends on y only modulo m. The omitted m consecutive
offsets contain just one representative per class. Hence some allowed
row i has a nonzero entry.

For this row the actual gains for words f g_i u v_j are

    sum_y F_j(y) − |S| + R(i,j).

They sum to zero over j since the placements v_j cover every residue.
To conclude that some gain is positive we must account for the first
term. If any column has positive first term, u v_j already expands S.
Otherwise all first terms vanish by averaging over j. The nonzero
entry then guarantees a positive gain in its row. The total cost is

    1 + (n−m−1) + (m−t+1) + (t−1) = n.

This completes all cases. Prepending the expanding words yields a
reset of length at most 1+n(n−2) = (n−1)².

## Scope and checks

The averaging method follows Arnold and Steinberg,
[Synchronizing groups and automata](https://doi.org/10.1016/j.tcs.2006.02.003).
For the regular action on the dihedral group itself see
[Steinberg](https://arxiv.org/abs/0808.1429), especially Section 5.
See also [Volkov's survey](https://arxiv.org/abs/2508.15655).
The proof uses the chain of divisors of a prime power. It does not
settle arbitrary composite degrees or the general conjecture. No
priority claim is made. The Fourier and partition arguments are paper
proofs. Run `python notes/check-prime-power.py` for finite checks and
`lean +leanprover/lean4:v4.33.1 notes/PrimePowerBudget.lean` for the
arithmetic only.

The Python check exhausts the third letter in degree 4 with reflections
−x and 1−x, retaining synchronizing cases. In degrees 8, 9 and 16
it uses an adjacent swap and all nonempty selections from a fixed
family of single-order defects. It checks reset thresholds and the
per-size expansion limits on all 989,118 nonempty proper targets across
225 synchronizing examples. It does not exhaust automata in those larger
degrees.
