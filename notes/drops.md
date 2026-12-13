# How many union sizes survive a drop of t blocks?

We use the [single-merge setup](merge-sizes.md) for complete
strongly connected automata, with no permutation or rank hypothesis.
The local statement applies even to a nonminimal coarsening.

Let P have u blocks and let T coarsen P to u-t blocks, t>=1.
For every letter f and every C in T assume that the inverse
image of C is a union of P blocks of total size |C|.

**Drop lemma.** Give each distinct old block size a formal variable.
For each C and f equate the sum of the variables in C with the sum
in its inverse image, counting the old blocks separately. The
solution space has dimension at most t+1. The number of distinct
union sizes in P, including 0 and n, is O_t((u+1)^(t+1)).
For t=1 and 2 respectively the following bounds suffice:

    1 + u + floor(u^2/3),       (u+1)^3.

The dimension concerns the displayed equations, not independence
of integer sizes over the rationals.

## Why at most t+1

Choose a letter uniformly and a state uniformly in the current old
block, then record the old block of the image. This gives an
irreducible stochastic matrix B: paths in the original automaton
project to walks with positive transition probabilities. Let R be
the u by (u-t) incidence matrix aggregating old blocks to new ones.
For any solution, repeat its coordinates on the corresponding old
blocks to get a row x. Then

    x (B-I) R = 0.

Indeed the destination new block of each old block is deterministic
for a fixed letter. The equations give this identity even before
averaging. The right kernel of B-I consists of constants by the
maximum principle and strong connectivity. R is injective and its
image contains the constants. Thus (B-I)R has rank u-t-1.
Repeating coordinates is injective, proving the dimension bound.

## From formal parameters to an integer count

Let L be the multiset of old sizes left after cancelling equal sizes
against the new multiset. Every old size is a nonempty subset sum
of L. To see this, consider any grouping of old blocks into the new
sizes, either the literal coarsening or an inverse grouping for
one letter. Draw a node for every group of at least two summands,
with its inputs and its sum as output. Cancel outputs against
inputs of equal value, connecting matched ports. This produces
trees since every path strictly increases in size. Unmatched inputs
are exactly L: singleton groups would cancel one copy on each side.
Thus any size participating in a nonsingleton group as input or
output is such a subset sum. A size absent from all these groups
would give a forward invariant union of blocks of that size, since
it passes singly in both the literal and all inverse groupings.
This union is proper: some literal group has at least two inputs.
Strong connectivity excludes it.

There are at most 2t elements of L because nonsingleton groups
of sizes k consume k-1 units of the drop. Hence the number r of
variables is at most 2^(2t)-1. To see why the dimension estimate
gives a uniform count, take l independent equation rows with
l equal to the rank. Their entries have absolute value at most
t+1. Represent each attainable size by one count vector in
[0,u]^r. Add all linear combinations of these l rows with integer
coefficients from 0 to u. Each representative gives (u+1)^l
distinct points and the clouds are disjoint: the actual size vector
annihilates every row. All lie in a box of side length at most
(1+2l(t+1))(u+1) in integer points per coordinate. Division gives
the asserted bound since r-l<=t+1.

## The first two drops

For t=1 the allowed sizes are a,b,a+b by the subset sum argument.
Let x,y,z be their counts (assign equal types consistently).
Choosing blocks gives coefficient pairs in the union of the integer
rectangles [k,k+x] times [k,k+y], for k=0,...,z. The first gives
(x+1)(y+1) pairs. Each shift adds at most x+y+1. The total is

    1 + u + xy+xz+yz <= 1 + u + floor(u^2/3).

For t=2, if L has at most three members the subset sum description
already gives the result by counting each coefficient from 0 to u.
Otherwise every grouping uses two pairs and consumes exactly L,
with no cancellation between their sums and inputs. Each old size occurs as an input or output
of some pair by the invariant-set argument above.

If there are four inputs, the two output values are fixed by the
multiset difference. The unordered pair types are forced: the
smallest input must pair with one of the other three. Two different
pairings giving the same multiset of sums must agree up to equal
inputs, by comparing the two sums containing the smallest input
with the sums in the other pairing. In detail, for pairings ab|cd
and ac|bd, a+b equals a+c or b+d, forcing b=c or a=d.

Write the two triples as {a,b,a+b} and {c,d,c+d}.
They must intersect. Otherwise the old blocks in the first triple
are exactly those grouped into new blocks with sizes in that triple,
both literally and under every inverse grouping. This contradicts
strong connectivity.

Keep formal input labels separate even when their values coincide.
Use just one shared equality, interchanging pairs and inputs as
needed. If a=c, or if a+b=c, substitution leaves three labels and
all six expressions have coefficients zero or one. If a+b=c+d,
write d=a+b-c and represent the common sum by a+b. Every expression
now has coefficients of absolute value at most one. Fix a choice
of expression for each block. For each label its coefficient in a
subset sum ranges over at most u+1 integers: the number of positive
and negative occurrences together is at most u. This proves the
cubic bound.

## Charging all levels

Use an initial partition with b<n blocks on a strongly connected
complete automaton with a singular letter. Each block has its size
preserved by every one-letter inverse image. Assume every target
cutting an initial block expands by inverse image within d letters.
Iterate the minimal coarsening making each old block map into a
single new block under each letter. Assume the chain ends at one
block (automatic for synchronizing inputs). Every transition meets
the drop lemma since each new block is a union of initial blocks.

Put N=n-2 and use the following nonnegative savings:

    S1(u) = max(0,n-1-u-floor(u^2/3)),
    S2(u) = max(0,n-(u+1)^3),
    w(v) = min(S1(v), (N+S2(v+1))/2, 2N/3),
    W = ceil(sum of w(v) for v=2,...,b).

Then the automaton synchronizes and its threshold is at most

    1 + (n-2)(d+b-1) - W.

As in the [union argument](merge-sizes.md), membership in the
union family at level i means every pullback through i-1 letters
is an initial union. A shortest exit preserves size until a block
is cut, then d further letters suffice. Starting with a one-letter
inverse collision, charge each size from 2 to n-1 at most once
and each level only for the distinct union sizes in this range.

A drop from u to u-t consumes the allowances N for the counts
u-t+1 through u. Only u is visited. It saves at least S1(u) or
S2(u) for the first two drops by deleting sizes 0 and n from the
counts. For t=2, both w(u-1) and w(u) are at most (N+S2(u))/2.
For t>=3 the skipped counts alone save (t-1)N >= 2tN/3.
Thus every drop pays its assigned weights. Integrality gives W.

For b=n-1 we obtain

    W = (2 sqrt(3) - sqrt(3/2)) n^(3/2) / 3 + O(n^(4/3)).

Indeed the cubic term S2 vanishes outside O(n^(1/3)) indices.
Replacing it by zero costs O(n^(4/3)). The remaining sum divided
by n^(3/2) is a Riemann sum for the positive part of
min(1/2,1-x^2/3), with total unscaled rounding and discretization
error O(n) by monotonicity and summing O(v+1) pointwise errors
through sqrt(3n). The coefficient is about 0.746, up from 1/3
in the earlier estimate. This comparison is between upper bounds.

## A family and checks

Use the [two-letter family](binary-filtration.md) with m>=20,
n=4m^2. The letter g cycles states 0 through 2m-1 in order.
The letter f cycles 0,2m,...,n-1, sends m to 0, and fixes the
remaining states. Unspecified states of g are fixed. The cycles
share 0. Only 0,m are identified initially, so b=n-1. The
imbalance of f is e_0-e_m, reversed by appending g^m, giving
d=m+1. The closure joins 2m to 0 by f and then the whole first
cycle by g and the remaining states by f.

The square requires saving (m-1)N. For 2<=v<=2m, S1(v)>=N/2
by substitution, so w(v)>=N/2. These indices suffice. The previous
even-index saving fails: it is at most the sum of n-4i^2 for
1<=i<=m, at most 2mn/3 by integration, below (m-1)N.
At m=20 the old saving, requirement and new saving are respectively
19755, 30362 and 47324.

Run [the checker](check-drops.py) with Python 3 and assertions
enabled. It extends the earlier subset search, checking the formal
rank, subset sums, local charges and reset comparison for all
unordered distinct strongly connected synchronizing letter pairs
in degrees 2 through 4 and all admissible initial partitions.
It also checks constructed groupings for drops 1 through 6,
the arithmetic through n=80 and m=20 through 50.
No proof assistant was used. These hypotheses impose no reflection
or letter-rank restriction, but controlling expansion after cutting
a block remains an assumption. The general conjecture remains open.
