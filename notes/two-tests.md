# Two binary tests for overlapping periods in odd degree

**Theorem.** Let a complete synchronizing automaton on Z/n, n odd,
have two reflection letters with offsets differing by a unit and a
rank n−2 letter f. If f has a triple output, the
[single-period result](reflection-span.md) applies. Otherwise write
a,b for its double outputs and c,d for the missing outputs. Put

    m = gcd(n,a−c,b−d),     l = gcd(n,a−d,b−c).

Every proper nonempty target expands by inverse image within n steps,
and the reset threshold is at most (n−1)², if **either**

* lcm(m,l) < n, or
* f preserves equality modulo m or equality modulo l.

Here preservation modulo m means that equal inputs modulo m have
equal outputs modulo m. No other letter has to preserve that relation.
The second condition is useful even when lcm(m,l) = n.

This adds a multiplicity argument to the [overlapping periods proof](overlap.md).
Neither the common factor nor the two grid dimensions need be prime.
The proof also works when the target lacks a primitive coefficient
at its least period.

## Setup

Comparable and coprime periods were handled in the
[coprime note](coprime-cover.md). Assume they overlap and are
incomparable. Set

    g = gcd(m,l),  A = m/g,  B = l/g,  N = gAB,  k = n/N,
    D = m+l−g.

Here A and B are coprime odd integers ≥ 3. Scale coordinates to make
the difference of reflection offsets one. Words act from left to right.
The imbalance h of f is +1 at a,b and −1 at c,d. Let W be the
orthogonal complement of its cyclic shifts. By the two matchings
calculation for odd n, W = V_m + V_l has dimension D, where V_t
consists of columns factoring modulo t. Indeed the vanishing orders
are exactly the divisors of m or l. The calculation uses only the
fact that two unit-circle chords with the same nonzero midpoint
coincide, and odd roots have no antipodal pairs.

A block is a class modulo g, with A rows modulo m and B columns
modulo l. Each cell contains k states. A binary vector in W is
constant on cells and uses just one axis in each block, possibly
different axes in different blocks. This follows from additivity:
a change of one summand forces the two binary endpoints independently
of the other summand. The exceptional points form a rectangle in
one block, with a,c in one row and a,d in one column. In particular

    gcd(l,a−c) = g,      gcd(m,a−d) = g.

For the first identity, b ≡ c and d ≡ a modulo l, so taking the
gcd with l of both differences defining m is the same as using a−c
alone. The other identity is symmetric. This replaces the prime-axis
assumption in the short placement argument.

## A length budget

For any L, placements x ↦ εx+i with L consecutive offsets of a
common sign cost at most L−1 each. For L odd use centred rotations,
and for L even use alternating reflections beginning with either
letter. See [the placement proof](reflection-span.md).

Fix a proper nonempty target S, identified with its indicator. A list
of suffixes with positive weights is balanced if the weighted average
of the pullbacks of S is the constant |S|/n. Prepending a common word
preserves balance. Suppose no word of length at most n expands S.
Then every balanced list of words costing at most D has **all** its
pullbacks in W. First, all have weight |S| by averaging. If F is one
outside W, some placement v among n−D consecutive offsets gives a
nonzero dot product of h with F composed with v. Indeed n−D consecutive
shifts span the cyclic orbit of h, since an earlier dependence makes
the initial span shift-invariant. Reflection preserves W and its
orthogonal complement. Prefixing f v now gives a nonzero gain for that
entry, and the gains average to zero. This contradicts the assumption
since the prefix costs at most n−D.

Also S itself belongs to W: otherwise use f followed by all n
placements, with gains of mean zero and some nonzero. We call a
binary column P a test below when P and its pullback by f are both
in W. In particular any member of a balanced list of cost ≤ D−1 is
a test under the no-expansion assumption, by prefixing f.

## Producing both tests

We produce a column test C distinguishing a,c and a row test R
distinguishing a,d. We give the construction for C. Interchanging
axes gives R, and the two lists need not coincide.

**If S is outside V_m**, its column part varies in at least one block.
Take D consecutive placements weighted in order by the coefficients of

    (1+X+...+X^(m−1)) (1+X^g+...+X^(l−g)).

These D coefficients are positive. This is a balanced list: the first
factor kills nonconstant frequencies of order dividing m and the
second kills the remaining nonconstant frequencies of W. As the
offset varies, the difference between the placed values at a and c
cancels the row part. It is l-periodic, nonzero somewhere since a−c
generates the multiples of g modulo l, and sums to zero in each
residue class modulo g. Thus even l−g consecutive offsets detect it:
the omitted g offsets in a period have one member per class. This
gives C within the allowed D placements.

**If S belongs to V_m**, let t divide m be its least period. Refine
equality modulo t by agreement modulo t after all words up through
successive lengths. If the partition stabilizes before splitting
a class modulo m, it is a congruence modulo some r dividing m and
divisible by t, by rotation invariance. The synchronizing quotient
expands the induced target within 2r−2 ≤ n by the
[averaging argument](reflection-span.md), a contradiction.

Thus some word u of length ≤ m−t+1 takes two states equal modulo m
to different residues modulo t: each strict refinement adds a block,
starting at t and staying at most m until the split. Follow u by
the t placements modulo t. These suffixes are balanced and at least
one pullback F does not factor modulo m by minimality of t. All are
in W by the length budget. Apply the preceding difference argument
to F, prepending a placement v of cost at most l−g−1 to the entire
list, so the selected entry now distinguishes a,c. Its list costs

    (l−g−1) + (m−t+1) + (t−1) = D−1

or less. Hence it gives C, including the required test after f.

## Two contradictions

**Cells with k > 1.** The joint level set

    E = {x : R(x) = R(a) and C(x) = C(a)}

is a union of cells. On the exceptional block R depends only on
the row and C only on the column. Therefore E contains a and none
of b,c,d. Its inverse image under f has size |E|+1. Yet that inverse
image is also a union of cells by the test property. Both sizes
must be divisible by k, impossible. No claim that the product of
the two indicators belongs to W is needed.

**Preservation of rows.** If f preserves equality modulo m it permutes
the rows: each output row has total indegree Bk, precisely one
input row. For C, count the ones on each row. Every count strictly
between 0 and Bk occurs a multiple of A times, since a block with
such a count uses columns and gives the same count on every row.
The exceptional block has such a count H. On pulling C back by f,
the multiset of counts changes by replacing two copies of H by H−1
and H+1. Indeed the two exceptional rows transfer one unit in opposite
directions between the two column values. The multiplicity of H
drops by two, contradicting divisibility by A ≥ 3 for the pullback.
Preservation of columns is symmetric using R.

This proves expansion. Start at a collision output and expand once in
one step. At most n−2 further expansions give 1+n(n−2) = (n−1)².

## Scope and checks

For instance, take n = 405, m = 27, l = 15. Map 27 to 0 and 15 to
42, fixing the rest, then interchange the images of inputs 1 and 2.
Neither coordinate is preserved, but k = 3. The criterion applies
in any synchronizing extension with the stated reflections. Adding
the swap (0 1) to reflections −x and 1−x suffices since conjugation
by rotations gives adjacent swaps.

Run 'python notes/check-two-tests.py'. It checks 7,068 single-block
binary patterns and mixed-target expansion witnesses in ten oriented
examples of degrees 135, 405 and 945. These local checks do not
enumerate all targets or assume that the displayed letters alone
synchronize. Run 'lean +leanprover/lean4:v4.33.1 notes/TwoTests.lean'
for the divisibility contradictions and length arithmetic. The
placement, refinement and structural arguments are paper proofs.

The underlying averaging method is due to
[Arnold and Steinberg](https://doi.org/10.1016/j.tcs.2006.02.003).
See [Volkov's survey](https://arxiv.org/abs/2508.15655) for background.
No priority claim is made. This argument leaves singleton cells with
neither coordinate preserved outside its two criteria. Some are covered
by the earlier three-prime theorem. Even degrees and the unrestricted
conjecture are not settled here.
