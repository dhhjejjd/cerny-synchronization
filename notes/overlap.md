# Overlapping periods for a letter of rank n−2

**Theorem.** Let n be a product of three odd primes, with repetition
allowed. Suppose a complete synchronizing automaton on Z/n contains
two reflection letters x ↦ a−x and x ↦ b−x with a−b a unit, and a
letter f of rank n−2. All further letters are arbitrary. Every
nonempty proper target expands by inverse image within n steps.
In particular the reset threshold is at most (n−1)².

The new case is a pair of overlapping periods. We give its proof also
for odd multiples of their lcm under the precise hypotheses below.
Words act from left to right. Write w* for pullback of columns by w.

## Reduction and notation

For a triple output use the [single-period result](reflection-span.md).
Otherwise f has two double outputs and two missing outputs. Let h be
its indegree vector minus one. By the [two matchings calculation](coprime-cover.md)
the zero orders of h are exactly the divisors of M or N, the gcds
of n with the two differences in each matching of double to missing
outputs. Oddness excludes antipodal pairs. Comparable periods and
coprime periods are already covered there.

Two incomparable proper divisors of a product of three primes with
nontrivial gcd must be m = gA and l = gB with g,A,B odd primes and
A ≠ B. Indeed each divisor needs a prime beyond their gcd. This is
the only remaining case. From now on assume these matching gcds and
allow n = kgAB with k any odd positive integer. Set D = m+l−g.
Write V_t for the columns factoring modulo t. The orthogonal
complement of the shifts of h is

    W = V_m + V_l,     dim W = D < n,

by Fourier diagonalization. A block is one residue modulo g. Its A
rows are the residues modulo m and its B columns the residues modulo
l in that block. Each cell contains k states. Membership in W means
constancy on each cell and zero alternating sum on every rectangle
within a block. Indeed these equalities give an additive row plus
column representation separately on every block.

The four exceptional outputs form the corners of a single rectangle,
with equal signs on opposite corners. Each matching gives equality
along one coordinate. The two rows and two columns are distinct:
coincidence along either axis would force both matching gcds to
contain that axis period. All row totals and column totals of the
indegrees are therefore unchanged.

## Turning a departure from W into expansion

Scale the coordinates so that the reflections differ by one in offset.
As in the [placement lemma](reflection-span.md), L consecutive offsets
of one sign cost at most L−1 each. Use centred rotations for odd L
and alternating reflections for even L. Any n−D consecutive shifts of
h, also after reflection, span its orbit space by cyclic dimension.
Thus for any F outside W some placement v of cost ≤ n−D−1 gives

    sum_y h(y) F(v(y)) ≠ 0.

A target outside W expands immediately with f and the full n placements:
the gains sum to zero and some are nonzero.

For later use let S be the indicator of the target. Suppose suffixes
s_j of cost ≤ D have a strictly positive weighted average of their
pullbacks equal to the constant |S|/n, and some F_j = s_j* S lies
outside W. If none already expands S, all have weight |S|. Choose v
as above for the distinguished column. For fixed f v the gains of
f v s_j are the displayed correlations and have weighted average zero.
One is nonzero, so one is positive. Total cost is ≤ n.

## Detecting row and column labels

The following observation is used for t = m or l. Suppose S has a
nonzero primitive order-t coefficient. If all shifts of S, pulled
back by w, belong to W, then w* V_t is contained in W. The assertion
also holds for all shifts of a reflected S.

Indeed, test the two defining equalities of W on these pullbacks.
A cell difference or a rectangle gives a signed sum of at most two
point masses minus as many point masses at the w-images. Correlation
with every shift of S vanishes. Project the signed vector modulo t.
Its primitive coefficients vanish by the correlation identity and
rationality. Its sum is zero and its support has size ≤ 4.

Such a vector must vanish. For t a prime square it is periodic modulo
the prime, so two nonzero residue classes would require at least six
entries. For two distinct odd primes it is additive on their product
grid by Fourier inversion. Orient the grid with at least five columns.
An empty column exists and forces the row summand constant. Two nonzero
columns would again require at least six entries. This proves the
observation since every function of the output residue now passes both
tests. In fact it suffices that the tested pullbacks span those of all
the shifts.

If w* V_m is contained in W, the label w(x) modulo m is constant on
cells and depends in each block only on rows or only on columns.
Each label indicator is binary additive, hence uses at most one axis.
Two nonconstant indicators using opposite axes would intersect.
When w = f this implies that f permutes the row labels. Indeed each
output row receives exactly Bk states. Counting in units of cells,
a row-dependent source block contributes multiples of B to any label
and a column-dependent one contributes multiples of A. Since
B = iB+jA for nonnegative integers forces i=1 and j=0, every label
receives one whole row. The analogous assertion holds for columns.
Both permutations cannot hold simultaneously: they would induce an
injection, hence a bijection, of cells, preserving all cell totals
contrary to the exceptional rectangle.

## Targets using both axes

Let S belong to W but to neither V_m nor V_l. Some block has genuine
row variation and another genuine column variation, since S is binary.
The order m occurs: otherwise S belongs to V_l if g=A, and to
V_A + V_l if g differs from A. In the latter case A and l are coprime,
so a binary column depends on just one coordinate by the
[coprime argument](coprime-cover.md), also impossible. Similarly order
l occurs.

Take D consecutive placements and weight them in order by the
coefficients of

    (1 + X + ... + X^(m−1)) (1 + X^g + ... + X^(l−g)).

All D coefficients are positive since m ≥ g. The polynomial kills
every nonconstant mode of W: the first factor covers orders dividing
m, and the second covers those dividing l but not g. Normalize by
the sum of coefficients. Thus the weighted average is constant.
The D placements span all translates of the chosen orientation of S
by cyclic dimension. Some placement pulled back by f must leave W,
or the label observation would give both permutations. The suffixes
f followed by a placement cost at most D. This proves expansion.

## Targets using one axis

By symmetry suppose S belongs to V_m. Its least period divides m.
For prime least period t use the [prime averaging argument](semiprime-reflections.md):
t placements span t−1 centred dimensions and cost t−1, hence expansion
within n. Otherwise its least period is m and primitive order m occurs:
for distinct prime factors a binary column missing that order would
depend on just one factor, and the prime-square case is immediate.

We seek a word w of length ≤ l−g+1 such that w* V_m is not contained
in W. This suffices: follow w by m placements, averaging uniformly.
The label observation gives a departure, and the suffix cost is at
most l−g+1+m−1 = D.

If any single letter works, we are done. Otherwise f permutes rows.
If all letters preserve equality modulo m, use the synchronizing
quotient on m equal-sized blocks. Its arbitrary targets expand within
2m−2 ≤ n by the [quotient argument](reflection-span.md).

In the remaining case some letter u has a row label u(x) modulo m
which varies with the column on some block. We show that w = f v u
works for a short placement v. Let y,z be the double and missing
outputs in one exceptional row. Their difference is a multiple
of m. Since their columns differ and B is prime, gcd(l,y−z) = g.
Only this projected displacement is needed.

Choose among l−g consecutive placements so that u(v(y)) and u(v(z))
have different row labels. To see existence, take an indicator U of
a row label varying with the column. Write U as a row part plus a
column part, the latter nonconstant on a block. As offset i varies,
the difference U(εy+i)−U(εz+i) cancels the row part. It is nonzero
somewhere because the displacement generates the column cycle in each
block. It is l-periodic with zero sum on each residue modulo g. The
omitted g consecutive offsets contain only one per class, so some
allowed offset works. The cost of v is ≤ l−g−1.

Finally assign each row the histogram of labels u(v(x)) over its Bk
states. Each nonconstant histogram (one with multiple labels) occurs
a multiple of A times: a column-dependent block contributes A equal
histograms, and a row-dependent block contributes none. The exceptional
block has a common nonconstant histogram H by the separation just
proved. Pull back further by f. It permutes rows, with all ordinary
row histograms unchanged up to permutation. The two exceptional rows
each transfer one count between the same two distinct labels in
opposite directions, since the labelling is column-dependent there.
Thus exactly two occurrences of H disappear. If w* V_m were contained
in W, the new multiplicity would still be divisible by A. This is
impossible for A ≥ 3. The word has the required length.

All targets are covered. One initial collision step and at most n−2
further expansions give 1+n(n−2) = (n−1)².

## A concrete witness and verification scope

In the [45-state example](coprime-cover.md), let f send 9 to 0 and
15 to 24, fixing the other states. Take the reflections −x and 1−x.
For S the union of 0 modulo 9 and 1 modulo 15, use f, then x ↦ −x−6,
then f, then x ↦ x−8. These cost 1+13+1+16 = 31. The inverse image
has size 9 instead of 8. This is a witness, with no minimality claim.
The calculation only needs the displayed letters; it also works in
any synchronizing extension.

Run 'python notes/check-overlap.py' for exact finite tests. It checks
2,332 two-element multisets via primitive projections, tests 2,172
single-block binary column colourings, and finds mixed-target expansion
words in 14 oriented examples of degrees 45, 63, 75, 105 and 135.
These are local tests, not exhaustive searches over automata.
Run 'lean +leanprover/lean4:v4.33.1 notes/Overlap.lean' for the
multiplicity contradiction, sparse support arithmetic and length
budgets. The structural argument is a paper proof.

The averaging method follows [Arnold and Steinberg](https://doi.org/10.1016/j.tcs.2006.02.003).
See also [Volkov's survey](https://arxiv.org/abs/2508.15655).
No priority claim is made. Even degrees can introduce antipodal
zero orders, and more prime factors can give composite grid axes.
The proof does not settle these cases in general or remove the
rank and reflection hypotheses.
