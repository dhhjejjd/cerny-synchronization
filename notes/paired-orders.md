# Two active prime orders in degree p^a q^b

Let n = p^a q^b with primes p < q and a,b ≥ 1. A complete synchronizing
automaton on Z/n contains x ↦ A₀−x and x ↦ B₀−x with A₀−B₀ a unit.
An order d > 1 dividing n is active when the indegree minus one of
some letter has a nonzero Fourier coefficient of order d. Assume
**p and q are both active**, possibly for different letters. This
just requires unequal totals of indegrees among residue classes for
each of the two primes. No rank assumption is made.

**Theorem.** Call a divisor mixed if it is divisible by pq. Set

    T = ((pq−1)(p−1)(q−1) − (p+q−2))/(p+q−1).

The reset threshold is at most (n−1)² if every divisibility antichain
of inactive mixed orders has size at most T. In particular it suffices
that min(a,b) ≤ T. A second sufficient condition is

    a ≤ floor(T) + floor((1−p/q)T).

For (p,q) = (2,3) it also suffices that a ≤ 3 or b ≤ 2. Thus, for
example, the following ranges require only the two active primes.
Each row allows the other exponent to be arbitrarily large.

| p | q | sufficient exponent condition |
|---|---|---|
| 2 | 3 | a ≤ 3 or b ≤ 2 |
| 2 | 5 | a ≤ 8 or b ≤ 5 |
| 3 | 5 | a ≤ 21 or b ≤ 15 |
| 5 | 7 | a ≤ 93 or b ≤ 73 |

This combines the [single prime saving](prime-anchor.md) with the
[staircase averaging polynomial](staircase.md). The two active orders
let us use the full saving from a mixed order at every size not
divisible by pq.

## An exact sufficient test

Let I be the inactive orders greater than one. Write M,A,B for the
maximum φ(d) over d in I divisible by pq, p, q respectively, using
zero for an empty maximum. In particular A,B ≥ M. For each nonempty
antichain J in I list its members d₁,...,dᵣ by increasing p-exponent.
Their q-exponents strictly decrease. Put

    L(J) = sum dᵢ − sum_{i=2}^r gcd(dᵢ₋₁,dᵢ),
    U = max({0} union {L(J)−1−sum_{d in J} φ(d) : J as above}),
    R = (pq−1)M + (p−1)(A−M) + (q−1)(B−M).

We claim U ≤ R suffices, even outside the table.

### Savings from an inactive order

If d is inactive and p divides d, a target S of size k not divisible
by p expands within n−φ(d) steps. The same holds with q in place of p.
Here is the argument including the case where both exponents exceed one.

Choose a letter f detecting p. The target mask detects p since otherwise
its value at one is divisible by p by cyclotomic irreducibility.
For either sign, sum the gains

    C(i) = sum_y (|f⁻¹(y)|−1) 1_S(±y+i)

by residues i modulo d. This folded correlation has mean zero and is
nonzero at order p by the Fourier product formula. It is zero at order d.
Write [j](X) = 1 + ... + X^(j−1). For a pure power d of p use [d/p].
For a mixed d use

    [d/p](X) [p](X^(d/(pq))).

These polynomials vanish on every nontrivial proper order dividing d.
In the mixed case the first factor covers divisors of d/p, the second
covers the remaining divisors of d/q. The coefficients are positive
on exactly d−φ(d) consecutive exponents starting at zero, by overlap
of the translated first factors. Hence every interval of this length
has weighted sum zero. It cannot vanish identically there, by the
Vandermonde matrix on at most d−φ(d)−1 supported frequencies. Some
folded gain is positive there.

Omitting φ(d) consecutive offsets modulo n still leaves all lifts of
such an interval modulo d. Thus some available actual gain is positive.
After rescaling A₀−B₀ to one, alternating reflections through length
l−1 realize l consecutive offsets with a common sign, using rotations
for odd l and reflections for even l. Taking l=n−φ(d) includes the
cost of f in the claimed bound. If no such d exists use the full n
offsets with f at total cost n.

### Charging the other sizes

At any size a target sharing an active order costs at most n by full
correlation. Otherwise let J be the maximal orders of its nonconstant
Fourier support. They lie in I. For cᵢ=gcd(dᵢ₋₁,dᵢ) use

    [d₁](X) product_{i=2}^r [dᵢ/cᵢ](X^cᵢ).

The coefficients are positive throughout an interval of length L(J),
since the preceding interval has length at least dᵢ₋₁ ≥ cᵢ. Each new
factor kills all nontrivial dᵢ-th roots except those already covered
at order dividing cᵢ. Consequently the centred indicators of the
corresponding placements have weighted average zero. Their span has
dimension k' equal to the number of nonconstant supported frequencies
by consecutive Vandermonde evaluation. Indeed the polynomial has
degree L(J)−1, so there are fewer than L(J) such frequencies.

By the [Arnold–Steinberg averaging argument](https://doi.org/10.1016/j.tcs.2006.02.003)
at most n−k' prepended letters suffice to leave the zero-sum hyperplane.
Otherwise the cumulative span stabilizes there, contradicting a reset
sending a centred indicator to a nonzero constant. The same prefix
preserves weighted balance and gives a positive gain somewhere.
Rationality gives k' ≥ sum φ(dᵢ), hence the cost is at most n+U.

Start by taking one inverse collision step. Write m=n/(pq). Charge
all sizes 2,...,n−1, including skipped ones. There are m−1 multiples
of pq. On the (pq−1)m−1 other sizes save at least M each. On the
(p−1)m multiples of q not divisible by p save an additional A−M,
and on the (q−1)m multiples of p not divisible by q save another
B−M. These last two groups are disjoint. Total savings are at least
(m−1)R, enough when U ≤ R. Prepending the expanding words gives a reset.

## Bounding the expense without listing antichains

Drop the subtracted gcd terms and the final minus one in the expense.
Pure powers contribute at most A/(p−1)+B/(q−1), since each prime
contributes at most one pure power. Each mixed d contributes exactly
C φ(d) to this relaxed sum, where C=(p+q−1)/((p−1)(q−1)).
The increments above M in the pure terms are covered by the increments
in R. It therefore suffices that every J satisfy

    sum_{mixed d in J} φ(d) ≤ T M.

Indeed C T + 1/(p−1) + 1/(q−1) = pq−1. This proves the width claim.

For the second condition, split the mixed orders into runs of
consecutive p-exponents. In a run successive totients decrease by
a factor at most p/q. If there are w mixed orders, there are at most
a−w+1 runs. When w > T this is at most floor((1−p/q)T) under the
stated condition. Summing the geometric series gives at most T M.

For 2 and 3 we have T=7/4 and C=2. If b ≤ 2, two mixed orders
must differ by one in their 3-exponents. Their totient ratio in the
direction of increasing 2-exponent is 2^j/3 for j ≥ 1. The smaller
is at most 3/4 of the larger. If a ≤ 3 and a pure power of two is
present, all mixed 2-exponents are smaller than its exponent, so
at most two occur, consecutive when there are two. Their sum is
at most (1+2/3)M. If no pure power of two is present, we can omit
the corresponding pure term, raising the allowed mixed sum to
(5−1/2)M/2 = 9M/4. Even three mixed orders contribute at most
(1+2/3+4/9)M, since then all three 2-exponents are consecutive.

## Verification and scope

Run [the checker](check-paired-orders.py) with Python 3.10+. It checks
2,652 antichains across small prime and exponent ranges, including
direct coefficient and residue checks. For each antichain it uses
only its own orders in the maxima, which is sufficient since R is
nondecreasing in M,A,B. The tests are finite and the proof is not
formalized in a proof assistant.

At n=36 use imbalances repeating (1,−1) and (1,−1,0) respectively,
adding the coefficients of X^s(1−X^12)(1−X^18) with s=0 and 2
respectively. Add one to get legitimate indegrees. Exact spectral
checks give active orders 2,3,36 jointly. Add reflections −x,1−x
and the swap (0 1) to ensure synchronization via adjacent swaps.
Here M=A=B=6 and U=13, giving 35²−29·6+5·13=1116 by the size count.
This is an upper estimate, with no exact threshold computation.

The argument does not cover arbitrary widths or remove either activity
assumption in general. No priority claim is made.
