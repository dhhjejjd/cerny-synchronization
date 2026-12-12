# A sparse averaging certificate for four-cycles of period 105L

Keep the odd-degree rank n−2 and two generating reflection assumptions
of the [cycle obstruction](cycle-obstruction.md), including synchronization
and the two incomparable matching periods m,l. Other letters are arbitrary.

**Theorem (computer-assisted).** A nonempty proper binary target whose
interaction graph is a four-cycle and whose least period is 105L,
with L a positive power of a prime greater than 7, expands within n steps.
The ambient n may be a larger multiple. All three cyclic orderings up to
reversal are covered.

Consequently, in the [four-cycle test](four-cycle.md), suppose the
surviving prime graph is triangle-free, each of its four-cycles contains
3,5,7, and no target under consideration can use 9,25,49 as divisors
of its period. The last condition holds, for example, if each of those
powers either fails the label test or divides neither matching period.
Then the reset threshold is at most (n−1)². Indeed a failure would use
exactly four coordinates forming a four-cycle by the triangle-free
argument. The period is the product of the four coordinate periods.
The theorem excludes it. As usual, one collision step and at most n−2
expansions suffice.

## 1. The shape of a binary four-cycle

Work modulo the least period, with four coprime coordinates. Number
the parts of the cycle as {x,y} and {z,w}. A missing edge means every
mixed difference on the corresponding two coordinates vanishes.
No three coordinates occur together in a Fourier term, as that would
give a triangle. Hence each contrast between two levels of x is an
integer-valued additive function of z,w in {−1,0,1}, independent of y.

Choose a contrast of x varying with both z and w. Such a pair of
levels exists: the two partitions of x-levels by equal effects on z
and on w are nontrivial, and some pair is separated by both. Otherwise
every pair across the first partition would agree in the second,
making the second trivial. Likewise choose a contrast of y. Each has
width two and its two summands each have width one (differences of
summands are integers). Thus the first contrast is supported on the
two diagonal boxes of a two-by-two partition of z,w, with values ±1.
The second vanishes there, since for fixed z,w the binary function
of x,y can vary on only one axis. Additivity forces the second
contrast to be constant on each of the four boxes, with opposite
nonzero values on the off-diagonal boxes.

Every x contrast must vanish on those off-diagonal boxes. Consequently
it is a scalar multiple of the first contrast. The same holds at
each vertex by symmetry. In particular, on flattening the indicator
into a matrix indexed by any one coordinate and the other three,
subtracting row zero from every row leaves rank at most one.

For a vertex v let h_v be its nonconstant level function obtained
from these scalar multiples relative to one fixed level. The
indicator lies in the tensor product of the spans of 1 and h_v,
since in each coordinate every slice is in that span. Centre each
h_v. The only nonconstant terms are singletons and products h_v h_u
on edges, and each edge coefficient is nonzero. Each h_v has full
period on its prime-power coordinate by minimality. It has a primitive
frequency there since all proper divisors divide the largest proper
divisor. Thus each edge product occurs as a Fourier order with both
prime powers in full.

## 2. Six missing placements

Write the cycle in order a,c,b,L where (a,b,c) is one of (3,7,5),
(7,5,3), (3,5,7). Put N = 105L. Let U be the sum of the spaces V_t
of columns factoring modulo the four edge products ac,cb,bL,La.
Its dimension d counts the distinct frequencies, hence

    d = 1 + ac + cb + bL + La − a − b − c − L.

Let [s](X) denote 1+X+...+X^(s−1). Use the polynomial

    P(X) = [c](X^a) [b](X^c) [L](X^b) [a](X^L).

It has degree M = d−1 = (a+b−1)L + K, K = c(a+b)−15.
Its zeros include every nonconstant frequency of U: the four
denominators in the geometric ratios remove each singleton once,
leaving each singleton once and each pair interaction once.

On 0,...,M its coefficients are positive except at

    J = {1,2,4,M−4,M−2,M−1}.

For the first three factors at L=11 this follows by direct multiplication
in the checker. Increasing L by one takes the union of that support
with its shift by b. The dense middle interval from 5 through degree
minus 5 overlaps its shift, and the three holes at each end persist
by symmetry and the available steps 3,5,7. The final factor takes
a union of copies at spacing L. The middle intervals overlap since
the degree before the last factor is bL+K. No new small steps occur.

## 3. Recovering the missing equations

Suppose expansion fails. As in the [length rule](cycle-obstruction.md),
S belongs to W = V_m + V_l of dimension D. Since each edge occurs
in the support, U is contained in W, so d ≤ D. Take d consecutive
placements with one common orientation and weight them by the
coefficients of P, dropping the six zeros. The list balances S.
Prepend any word u of length ≤ D−d+1. All retained pullbacks belong
to W, since their cost is at most D.

Test a defining equation of W: either equality within a cell, or
the alternating sum on a rectangle. As the placement offset j varies,
the left side F(j) is a signed sum of two or four translates of the
binary target on Z/N (the common sign affects the fixed arguments,
not the offset). Start the index at the first placement. Then

* F has values in {−2,−1,0,1,2} and is zero on [0,M] outside J.
* F has mean zero and frequencies in U, so the coefficients of P
  annihilate it by convolution. The coefficients are palindromic.
* In CRT rows modulo L and columns modulo 105, subtracting the
  first row leaves rank at most four by Section 1 and subadditivity.

The exact finite certificate below shows the only such F is zero.
Hence even the omitted equations hold for every offset. Fourier
projection and the odd-order chord argument in the
[three-prime note](three-primes.md) give u*U contained in W:
for each edge one character of full edge order suffices to test
all functions of that residue.

For completeness the spans of the pullbacks of U through successive
word lengths start at d and stay within D for D−d+1 rounds. They
stabilize to an invariant E inside W containing S. Pullback by the
rank n−2 letter is injective on W: a kernel column is supported on
two missing states, while each additive block has a clean row and
column since both axes have length at least three. Thus pullback
is onto E. Its collision pair agrees on all columns of E. Agreement
on E is a nontrivial proper congruence and, by rotation invariance,
is modular. The synchronizing quotient expands the induced target
in at most twice its size minus two by the averaging argument, and
equal block sizes lift the gain. This contradicts failure within n.

## 4. Why only finitely many L need checking

The monic recurrence with constant coefficient one fixes the sequence
from its first M entries. Compute a basis of six responses by placing
one unit at a gap j and setting the other initial entries to zero.
The ordinary generating series for that response is

    (X^j P(X) truncated to degrees < M) / P(X).

For j = h in {1,2,4}, this equals X^h minus X^M times a polynomial
of degree ≤ h divided by P. For j = M−h it equals X^(M−h) times
a polynomial of degree < h divided by P. Those small polynomials
are independent of L by palindromicity and the fixed first five
coefficients. Now

    1/P = H(X) (1−X^L) / ((1−X^(aL))(1−X^(bL))),
    H(X) = (1−X^a)(1−X^b)(1−X^c) / ((1−X^(ac))(1−X^(bc))).

The coefficients of H are periodic from index zero with period 105:
the common roots of the denominators are cancelled at least once,
the remaining poles are simple 105th roots and the fraction is proper.
Extend coefficients by zero at negative indices.

For 0 ≤ z < L the entries at indices z+iL, 0 ≤ i < 105, form
the row z, reordered into CRT column order by residues modulo 105.
Apart from the explicit impulses at indices 1,2,4, every basis value
is a sum of H-coefficients at indices

    z + sL − k,     K−4 ≤ k ≤ K+4 ≤ 45,

with integer s. Indeed expand the last two geometric denominators;
the summation indices and weights in units of L are independent
of L. Only s ≥ 0 can contribute, and s is bounded above by 104.
For L ≥ 151, terms with s > 0 always have nonnegative index;
when s = 0 the sign depends only on z relative to k. Thus for
z < 46 the row depends only on z and L modulo 105 (with z fixed).
For z ≥ 46 it depends only on both residues modulo 105, and every
such z residue is present. The same description holds for all six
responses jointly. Consequently the set of row types, including
the distinguished zero-index row, depends only on L modulo 105.
Repeated rows affect neither entry bounds nor the centred rank.

It suffices to test odd L below 151 coprime to 105 starting at 11,
then the representatives 151 through 255 coprime to 105, including
even representatives. The latter serve only as recurrence matrices.

## 5. Reproduction and scope

Run 'python notes/check-cycle-105.py' with NumPy and assertions enabled.
It enumerates 243 parameter triples with L, testing 5^6 initializations
each (3,796,875 total). It discards sequences leaving [−2,2].
For all 1,170 nonzero survivors, centred rank reaches five modulo
101, proving rank at least five over the rationals. The basis is
formed with Python integers. Explicit size checks precede bounded
integer matrix arithmetic. Additional regressions check complete
cyclic recurrences on selected cases and compare 15 pairs of CRT
row sets separated by 105. For L=11 the three orientations have
16, 10 and 6 nonzero bounded candidates respectively.

Run 'lean +leanprover/lean4:v4.33.1 notes/Cycle105.lean' for the
cutoff, residue coverage and length arithmetic. The structural
argument and the periodic reduction are paper proofs. The matrix
exclusion relies on the finite program; it is not formalized in Lean.
The averaging method follows [Arnold and Steinberg](https://doi.org/10.1016/j.tcs.2006.02.003).
No priority claim is made. Four-cycles with other coordinate periods,
graphs with triangles and the unrestricted conjecture remain outside
this result.
