# Isolating the top order across gaps with short words

Take n=P Q, P=p^a, Q=q^b with distinct odd primes and positive
exponents. Consider a synchronizing complete automaton on Z/n
with two reflection letters whose offsets differ by a unit.
Write h_w for the indegrees of a word minus one. An order is active
if some **letter** imbalance detects it in Fourier space.

**Theorem.** Assume every residue modulo n/q receives exactly q
inputs under each letter. Suppose the rational span of h_w for
words of length at most s contains a nonzero vector supported
in Fourier space only at primitive n-th roots. Then every nonempty
proper target expands by inverse image within n+s-1 letters.

The row hypothesis is equivalent to inactivity of all nonconstant
orders dividing n/q. Other letter frequencies need not be upward
closed. The short-word vector can use negative coefficients.
For s=1 the square follows immediately.

**A two-step corollary.** Let a>=3. Suppose the active orders are
exactly m=p Q and n, and the isolation test holds with s=2. Then
the reset threshold is at most

    (n-1)^2 - (F-1)(n/p-m) + n-F-1,   F=(p-1)(q-1).

This is below the square. The intermediate orders p^i Q for
2<=i<a are all inactive. Both prime orders are inactive as well.
The [upward closure test](grid-closure.md) does not apply to this
activity pattern.

## Why a signed test suffices

Let V_j denote the columns depending only on residues modulo j.
Set W=V_(n/p)+V_(n/q) and D=n-phi(n). The two divisor lists cover
precisely the proper orders, including 1. Any nonzero rational
isolated vector v as in the theorem has every primitive n-th
frequency by cyclotomic irreducibility. Thus D is the dimension
of W and phi(n) consecutive placements of v of either common
orientation span its orthogonal complement by Vandermonde evaluation.
Normalize the reflection offset difference to one. For L consecutive
offsets of a common sign the cost is at most L-1, using centred
rotations for odd L and alternating reflections for even L.

Assume a target S has no expansion within n+s-1. Then S belongs
to W: for each short word w use n placements after w. The gains
have zero mean, hence vanish. Taking the linear combination gives
orthogonality to the orbit of v.

More generally, consider a positive weighted list of words of
length at most D whose pullbacks of S average to the constant
|S|/n. Every pullback has size |S| by nonexpansion. If one is
outside W, some placement of v through cost phi(n)-1 detects it.
So does some actual h_w in the representation at that same placement.
Prepending w and the placement to the entire list gives gains
averaging to zero with one nonzero, hence a positive gain. The
total length is at most s+phi(n)-1+D. Thus all the pullbacks
belong to W. Signs enter only the nonzero test.

## Lifting and the row obstruction

We give the details adapting the [staircase proof](staircase.md).
Take the divisibility-maximal orders t_1,...,t_l in S, sorted by
increasing p-exponent and thus decreasing q-exponent. Let
U=sum V_(t_i), d=dim U. For i>=2 put c_i=gcd(t_(i-1),t_i).
The new orders at step i are the divisors of t_i not dividing c_i,
so d=t_1+sum(t_i-c_i) over the subsequent indices. Write
[j](X)=1+...+X^(j-1). The polynomial

    [t_1](X) product_{i>=2} [t_i/c_i](X^(c_i))

annihilates all nonconstant frequencies of U. It has positive
coefficients throughout degrees 0 to d-1: before each new factor
the interval length is at least t_(i-1)>=c_i. Weighting d consecutive
placements by these coefficients gives a constant average. Their
span contains the occurring characters by Vandermonde, since the
number of frequencies is at most d and reversal preserves support.

Prepend any word u of length at most D-d+1. The previous test puts
all resulting columns in W, hence also the pullbacks of those
characters. In a space V_M+V_L the compatible residue pairs form
rectangles within blocks modulo gcd(M,L). Membership means constancy
on cells and zero alternating sums on rectangles. For a pulled-back
odd-order character the two pairs of values with equal sum must be
the same unordered pair: the chord midpoint is noncentral and
determines the endpoints. Thus every function of the corresponding
residue labels passes the same tests. It follows that u*U lies in
W through this length, where the star denotes pullback.

The cumulative spans start at dimension d and cannot grow strictly
for D-d+1 rounds inside W. Stabilization gives a letter-invariant
space E with U contained in E contained in W. The rotation has
simple spectrum so E is spanned by characters. If the lcm e of
their orders is proper, equality on E is congruence modulo e.
The induced target in the synchronizing quotient expands within
2e-2: average its centred column over e placements of cost e-1,
then grow their span under pullbacks until the first nonzero column
sum within e-1 more rounds. Invariance before escape would contradict
a reset, and the average supplies a positive sign. Equal class sizes
lift the gain and 2e-2<=n.

Otherwise choose the largest order r=P q^j in E containing the
full p-part. Then j<b since n is absent, and E lies in
V_r+V_(n/p). Applying the same odd-order label argument to a
character of order r shows that every letter pulls each r-label
indicator into this grid. Each such indicator has weight B=n/r
after pullback, by the row hypothesis since r divides n/q.
Each block is a p by B grid with one point per cell. A binary
additive array depends on one axis: a nonzero row difference
forces both rows constant, hence the column term constant. Thus
the total selected size is xB+yp=B with nonnegative integers x,y.
Since B is a power of q, the only solution is x=1,y=0. Each
letter therefore permutes the entire r-rows. This contradicts
synchronization and proves the theorem.

## Paying the extra step

For the corollary put t=n/p. Every target sharing order m with
a letter expands within n-t+m. Indeed fold the correlations of
the letter imbalance with the target by summing offsets modulo t.
Only order m survives, and its coefficient is nonzero since both
inputs are rational and detect m. The folded sequence has period
m and zero mean. Among n-t+m consecutive offsets there are all
lifts of m consecutive residues modulo t. A positive folded gain
therefore yields a positive actual gain, for either orientation.
The cost includes the letter itself.

If S misses order m, both its size and complement size are sums
of nonnegative multiples of p and q. To see this, fold the mask
modulo m. Absence of the primitive order places the counts in
V_(m/p)+V_(m/q) on that quotient. Each p by q block is additive
and admits nonnegative integer row and column summands by subtracting
row minima. Summing proves the claim. In residue qi modulo p for
0<=i<p the least representable number is qi. Summing floor(qi/p)
gives F/2 gaps because the remainders permute the residues.
These gaps lie below pq and their reflections about n/2 are
disjoint since n>=2pq. Thus at least F sizes force order m,
including size one. Compare [skipped levels](skipped-levels.md).

Start with a one-letter inverse collision. Of sizes 2 through n-1,
charge F-1 the cheaper cost and n-F-1 at most n+1, even if skipped.
This yields the stated bound. Indeed t-m >= t(1-1/p), and
(F-1)(1-1/p)>=p: for p=3 use q>=5, and for p>=5 use F-1>=2p-3.

## Examples and checks

Use reflections A(x)=c-x and B(x)=c+1-x with c=m/p+m/q.
Choose z outside residues 0,c modulo p and with
2z+n/p+n/q different from c modulo n. Such a z exists since
at most one value fails the latter test. In the cyclic polynomial
ring modulo X^n-1 take the imbalance

    [n/m](X^m)(1-X^(m/p))(1-X^(m/q))
      + X^z (1-X^(n/p))(1-X^(n/q)).

The two supports are disjoint modulo p and each summand has
coefficients in {-1,0,1}. They detect precisely orders m and n,
respectively. Assign outputs in sorted order with these indegrees
plus one to obtain f. The first summand is fixed by A. The second
is reflected to a distinct translate of itself, which differs
because it has primitive support. Thus h_f-h_(f A) isolates n.
With only these three letters isolation at length one is impossible.
To ensure synchronization for all parameters one may add the swap
of 0 and 1: conjugate swaps generate every permutation, so any
pair can be moved to a collision. This does not change letter
imbalances or the isolation deadline.

Run [the checker](check-isolated-top.py) with Python 3.10+.
It verifies 2240 arithmetic tuples and ten exact Fourier examples.
Without adding the swap it checks synchronization by pair BFS at
n=135,189,297,375,405. At n=135 the bound is 17872 versus 17956.
This is an upper bound, not an exact reset length. No formal proof
assistant was used. The averaging background is
[Steinberg](https://arxiv.org/abs/0910.0410). No priority claim is
made. General imbalances need not pass the short isolation or row
tests. The unrestricted two-reflection problem remains open here.
