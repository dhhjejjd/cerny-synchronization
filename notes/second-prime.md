# An active order q in odd degree p^a q

**Theorem.** Let n = Pq with P = p^a, a ≥ 1, and p,q distinct odd
primes in either size order. A complete synchronizing automaton on
Z/n contains two reflections with offsets differing by a unit.
Suppose some letter has unequal input totals in the output residue
classes modulo q. Then the reset threshold is at most (n−1)².

There is no hypothesis on order p, the ranks, or the growth of short
word imbalance spaces. Together with the [order p theorem](prime-anchor.md)
this covers odd p^a q whenever **either** prime order is active.
The proof uses the action of arbitrary words on residue labels to
handle a long chain of inactive p-powers. The two reflections alone
need not provide a short averaging list of high rank.

## Notation and ingredients

Write h_f for the indegrees of letter f minus one. Call an order
active if some h_f has a nonzero Fourier coefficient of that order.
Rationality gives every primitive frequency of the order. The
hypothesis is exactly activity of q. A target is missed if the
nonconstant support of its indicator has no active order. Denote
by V_d the functions factoring modulo d.

Let R be the largest inactive pure p-power, or 1 if absent. Let
t = gq be the largest inactive mixed order (divisible by pq), with
g a power of p. If none exists set g=1 and omit t. Define

    B = φ(t) if t exists, otherwise 0.
    A = φ(R) if R>1 and some smaller p-power is active, otherwise 0.

We recall three facts, with lengths counted in the original letters.

1. A target sharing an active order expands within n steps. For a
   chosen letter the gains after placing its output by an offset
   are correlations with its imbalance. They have mean zero and
   are not identically zero. After rescaling the offset difference
   to one, alternating the reflections through length l−1 gives l
   consecutive offsets of one sign (rotations for odd l, reflections
   for even l). Use l=n.
2. At sizes not divisible by q the cost is at most n−B. When A>0, sizes
   not divisible by p cost at most n−A. For the first saving apply
   the [folded correlation test](paired-orders.md) at t, using order
   q. For the second, any smaller active p-power dividing R works:
   a target of size coprime to p has every p-power frequency by
   cyclotomic divisibility at one. Folding the gain modulo R gives
   a nonzero mean-zero function of period dividing R/p, since R is
   inactive. Omitting φ(R) consecutive offsets still leaves all lifts
   of R/p consecutive residues, one with positive folded gain.
   If B=0, activity of q gives the first bound directly.
3. For a missed target let J consist of its divisibility-maximal
   nonconstant orders. These are at most one pure power d of p and
   one mixed order u. Put l=d or u for a singleton, and
   l=d+u−gcd(d,u) for a pair. The [two-period lemma](two-period-budget.md)
   gives l placements of length at most l−1 whose positive weighted
   average on the indicator is constant. Their span contains all
   translates, hence a character of each order in J. The cost to
   expand is at most n+l−1−sum_{j in J} φ(j) by dimension growth.
   For a pair the weights are the coefficients of
   [d](X)[u/c](X^c), c=gcd(d,u), with [v]=1+X+...+X^(v−1).

## The easy expense bounds

Put C=(q−1)B. For a mixed u we have

    u−φ(u) ≤ (q−1)φ(u) ≤ C,

since q(1−1/p)(1−1/q) ≥ 1 for distinct odd primes.
A pure d contributes at most d/p. Dropping the subtracted gcd
in the two-period lemma therefore bounds the expense above n by
C + A/(p−1) when A>0. When R ≤ g, a pure singleton costs at most
n+C since R/p ≤ C if t exists. A pair in that case may still
include a smaller mixed u. Writing u=vq, its expense is

    d/p + (q−1)v/p − 1 ≤ qg/p ≤ C.

Here d>v by incomparability and the last inequality follows from
(q−1)²(p−1) ≥ q. When t is absent and R=1 no target is missed.

It remains to prove cost at most n+C when R>g and A=0. In this
case **all** nonconstant orders dividing R are inactive.

## Lifting the characters through arbitrary words

Let W be the span of the constant and all inactive characters, of
dimension D. It is the orthogonal complement of all translated
letter imbalances by Fourier diagonalization. Define

    W' = V_R + V_t,    D' = R+t−g

when t exists, and W'=V_R, D'=R otherwise. We have W contained in
W'. The only possible extra orders in W' are q times divisors of
g/p when t exists, because t itself is inactive. Consequently

    δ = D'−D ≤ (q−1)g/p ≤ C

in that case, and δ=0 otherwise.

Suppose S fails to expand within n+δ. Take the l placements from
fact 3. For every word w of length at most D'−l+1 the pullbacks by
w of these placed indicators belong to W. Indeed their weighted
average remains constant and each has the original weight by failure
of expansion. If one lies outside W, some letter f and one of n−D
consecutive common-sign offsets give nonzero correlation with it.
For each f this many shifts span its orbit, since its supported
frequencies number at most n−D and consecutive evaluation is
Vandermonde. Reversal preserves frequency orders. Prepend f and that
placement to the list. The gains average to zero and one is nonzero,
so some gain is positive at total cost at most

    (n−D) + (D'−l+1) + (l−1) = n+δ.

We now use the [odd-order label lemma](staircase.md). Within each
block modulo g the R and t residues form a rectangular grid, with
possible repetitions of each cell. Membership in W' means constancy
on cells and zero alternating sums on rectangles. For a pulled-back
character of odd order j, equality of two sums of two character
values forces equality of the two unordered pairs: a noncentral
chord midpoint determines the chord, and antipodes are impossible.
Thus every relabelling of those j values satisfies the same tests.
For W'=V_R only constancy on cells is needed.

Let U be the sum of V_j for j in J. Its dimension is l. By the span
assertion and the label lemma, w*U lies in W' through length D'−l+1.
The cumulative spans starting at U must therefore stabilize, yielding
an invariant space E containing U inside W'. This step recovers
whole label spaces even when the original indicator lacks many
frequencies.

The generating rotation has simple spectrum, so E is spanned by
characters. Let m be the lcm of their orders. If m<n, equality
modulo m is exactly equality on all functions in E, hence is a
congruence under every letter. The synchronizing quotient has the
same reflection property. Its proper target induced by S expands
within 2m−2 by uniform placements and dimension growth as in the
[averaging proof](semiprime-reflections.md). Equal fibre sizes lift
the gain, and 2m−2 ≤ n. This contradicts the assumption.

If m=n then R=P, t exists and E contains a character of order P:
no divisor of t has the full p-part. For each letter f the label
lemma gives f*V_P contained in W'. Every output residue modulo P
receives exactly q inputs since all nonconstant orders dividing P
are inactive. In each block modulo g its pulled-back indicator is
binary and additive in rows and columns, so it depends on only one
axis. Indeed a nonzero row difference forces the two endpoint
values in every column. Each selected row contributes q inputs
and each selected column contributes P/g. Therefore

    q = xq + y(P/g),    x,y nonnegative integers.

Since P/g > 1 is coprime to q, the only solution is x=1,y=0.
Each letter permutes the P whole rows. This precludes a reset.
The contradiction completes the lifting argument.

## Total cost

Take one inverse collision step. There are (q−1)P−1 nonmultiples
of q among sizes 2 through n−1, saving B each. The P−1 multiples
of q cost at most n+C+A/(p−1) each. When A>0, on the P−P/p
multiples of q not divisible by p we can instead pay n−A, saving
at least A relative to that upper bound. The inequalities

    ((q−1)P−1)B ≥ (P−1)C,
    (P−P/p)A ≥ (P−1)A/(p−1)

hold for p ≥ 3. Charging skipped sizes as well gives at most
1+n(n−2)=(n−1)².

## Checks and limits

Run [the checker](check-second-prime.py) with Python 3.10+. It tests
5,680 arithmetic tuples and a three-letter synchronizing example
on 45 states with reflections −x and 1−x. The third letter assigns
outputs in sorted order with indegrees 1+h, where h repeats
(1,−1,0,0,0) plus the coefficients of X³(1−X^15)(1−X^9).
Its active orders are exactly 5 and 45. Here R=9, t=15, δ=4.

All 54,870 proper nonempty binary targets in V_9+V_15 were checked.
53,340 share order 5. All 1,530 missed targets admit expansions
using two occurrences of the third letter with rotations. These
checks do not bound the rotation cost by two or enumerate all
subsets of the automaton. The proof is on paper with no new
proof-assistant formalization. The averaging method follows
[Arnold and Steinberg](https://doi.org/10.1016/j.tcs.2006.02.003).
No priority claim is made. The case of two inactive prime orders
and the even-degree label obstruction remain open in general here.
