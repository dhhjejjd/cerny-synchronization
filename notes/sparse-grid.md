# Few positive coordinates force upward Fourier support

Consider a complete synchronizing automaton on Z/n with two reflection
letters whose offsets differ by a unit. For a letter f write h_f for its
indegrees minus one. Put p equal to the least prime factor of n.

**Theorem.** Suppose a nonzero rational linear combination v of the
letter imbalances has s positive coordinates. Every nonempty proper
target expands by inverse image within n letters in either case:

* n is odd with at most two distinct primes, and s < p;
* n is odd with three distinct primes, and s < p and s <= 3.

Hence the reset threshold is at most (n-1)^2 by starting with an
inverse collision and growing at most n-2 more times. One may negate
v. In particular it suffices to count the output states of indegree
at least two for a single singular letter. Their indegrees need not
be two. An image of size p-1 can already meet this test, even with
rank defect n-p+1. Other letters are unrestricted.

We use the [small invariant grid theorem](small-grid.md) with the
actual support of a selected vector instead of demanding isolation
of the primitive space. We first show why the latter demand can fail.

## Activity at n does not imply primitive space inclusion

Take n with two distinct odd prime factors, A(x)=-x, B(x)=1-x, and
f sending 0 to 1 and fixing the rest. This automaton synchronizes:
the two reflections generate rotations, so conjugation gives every
collapse of i to i+1 fixing other points. Applying the collapses
successively from i=0 through n-2 resets the set.

Write b_j=e_(j+1)-e_j, indices modulo n. The sole nonzero letter
imbalance b_0 has all nonconstant orders active. For H_i the span
of word imbalances through length i, and 1<=i<=n-1,

    H_i = span of b_j for -floor(i/2) <= j <= floor((i-1)/2).

Indeed H_(i+1)=H_1+sum_g g_*H_i by appending letters. The reflections
take start j to -j-1 and -j up to sign. Their union with the old
interval gives the next interval. Pushforward by f changes any
column by a multiple of b_0. The edges are independent since they
form a path. Thus at K=phi(n), H_K has dimension K but contains
b_0 with nonprimitive frequencies. It cannot contain the whole
K-dimensional primitive space. This refutes automatic inclusion,
not the reset bound. The rank n-1 case itself was already covered
by [the cyclic span criterion](reflection-span.md).

## A primitive projection lemma in arbitrary degree

Let d>1 be any integer with least prime factor l. A nonzero real
zero-sum vector u on Z/d with fewer than l positive coordinates
has a nonzero primitive Fourier coefficient.

Use CRT coordinates modulo the exact prime powers r^a dividing d.
On each such coordinate take the orthogonal projection subtracting
the mean on each fibre modulo r^(a-1). Its frequencies have exact
order r^a. The tensor product projects onto primitive frequencies
of order d. Divide the matrix by its common positive diagonal
entry to obtain a symmetric matrix C. A local factor in C is 1
at equal coordinates, -1/(r-1) at different coordinates in the
same fibre, and zero otherwise.

Let S be the positive support of u and j=|S|. On S the vector
C 1_S has entries at least

    1-(j-1)/(l-1) >= 1/(l-1).

Outside S every positive contribution needs differences in at
least two prime coordinates. If there is a second smallest prime
q, the entries there are at most

    j/((l-1)(q-1)) <= 1/(q-1) < 1/(l-1).

With only one prime the upper bound is zero. The strict separation
and equal positive and negative mass give a positive pairing of
u with C 1_S, proving the lemma.

For rational v on Z/n as in the theorem, fold by summing on residues
modulo any divisor d>1. Folding cannot increase the number of positive
coordinates. Since the least prime of d is at least p, the lemma
shows that missing order d forces the entire fold to vanish. Hence
all divisors of a missing order are missing. Equivalently the set
J of detected orders is closed under multiples. Rationality means
each detected order occurs on the whole primitive orbit.

The strict threshold is sharp for this implication. For n divisible
by distinct primes p<q take +1 at the p multiples of n/p and -1 at
their translates by one. The top order vanishes while order q is
present. This is a valid letter imbalance. Nothing here excludes
a reset bound at equality.

## Why three primes are allowed

Let d be a minimal detected order involving three primes. The fold
u modulo d is nonzero, but summing along the last digit of any one
prime gives zero by minimality and the vanishing of the proper folds.
Split the CRT array into blocks by fixing all lower digits. In every
block each coordinate line sums to zero.

A nonzero array on t axes with this property has at least 2^(t-1)
positive entries. For one axis this follows from zero sum. For
larger t, slice perpendicular to one axis. At least two slices are
nonzero by the line through any nonzero entry. Each nonzero slice
satisfies the same condition on the other axes. Induction proves
the count. Thus three axes require at least four positive sites,
impossible under the stated hypothesis. In particular every minimal
member of J involves at most two primes in both cases of the theorem.

## Closing the expansion bound

Write K for the number of individual frequencies in J. Some letter
detects each order in J by linearity. Alternating the two reflections
through length K-1 realizes K consecutive offsets of one common sign
after scaling their offset difference to one. Applying them to v gives
K independent columns by Vandermonde on its supported frequencies.
Reversal preserves the support. They belong to H_K since a permutation
suffix pushes a letter imbalance to the imbalance of the resulting
word. Thus the J-space lies in H_K. The small-grid theorem at e=0
now proves the claim. In the example b_0 above this uses K=n-1,
rather than K=phi(n).

## A separate test using positions with two primes

For n=p^a q^b, p<q, both odd, the same conclusion holds if the
following test passes for every divisor d>1. Mark the residues
modulo d hit by positive coordinates of v. For pure d require
no complete last-digit fibre to be marked. For mixed d, in each
last-digit p by q block forbid a fully marked rectangle of size
A by B with A/p+B/q>1. These can be arbitrary row and column sets.

Indeed if order d is missing, its folded vector lies in the sum of
the spaces factoring modulo d/p and d/q (just the one space for
a pure power). This follows by listing all proper Fourier orders.
In the pure case any positive fibre would be fully marked.
In the mixed case write the entries of one block as x_i-z_j.
For any real threshold t the rows with x_i>t and columns with
z_j<=t form a positive rectangle. The test implies the fraction
of x_i above t is at most the fraction of z_j above t, including
when one set is empty. Integrating over an interval containing
all entries shows mean(x)<=mean(z). Equality requires identical
empirical distributions, which by coprimality of p and q must be
concentrated at one common value. Hence every nonzero block has
strictly negative total, impossible in a zero-sum fold. This again
gives upward support and the preceding argument applies.

For instance take n=15 and positive support {0,1,3}. Modulo 3
and 5 this omits a residue. On the 3 by 5 grid three marked sites
can violate the rectangle test only if they fill a column, which
they do not. This permits s=p. Take v equal to +1 on these sites
and -1 on {2,4,5}, zero elsewhere, for a realizable example.

## Verification and limits

Run [the checker](check-sparse-grid.py) with Python 3.10+.
It checks primitive projection kernels in eight degrees, the path
recursion, threshold examples and high-defect imbalances at 20 sets
of parameters. It tests 115676 nonzero additive blocks of nonnegative
total for the rectangle conclusion and 32808 finite correlations.
These are exact integer regression tests, not a proof-assistant
formalization. The sign condition is sufficient. The general
two-reflection problem and the unrestricted conjecture remain open.
For averaging background see [Steinberg](https://arxiv.org/abs/0910.0410).
