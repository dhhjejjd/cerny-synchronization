# Several maximal gaps and the threshold 2p

Let n=p^a q^b with p<q distinct odd primes and a,b positive.
Consider a complete synchronizing automaton on Z/n with two
reflection letters whose offsets differ by a unit. Other letters
are unrestricted.

**Theorem.** For a singular letter f let h be its indegrees minus
one. Put s equal to the smaller of the number of positive and the
number of negative entries of h. If s<2p then the reset threshold
is at most (n-1)^2.

This extends the [single-chain bound](chain-payment.md) from s<=p.
We use two counts: the number of different prime-power levels on
which a folded imbalance can survive, and the number of target
sizes which may need extra steps. We also obtain a test independent
of s.

## The budget with no sign restriction

Use only h to define the active orders A by nonzero Fourier
coefficients. A gap is an inactive divisor d>1 with nonzero fold
(sum over each residue modulo d), equivalently with an active
divisor. Order 1 is never active. Write M for the divisibility-maximal
gaps, P for the active prime powers, and

    D = product over t in P of the prime underlying t.

Each power contributes separately, so D divides n. If M is empty,
upward closure gives the square by the [small grid argument](small-grid.md)
as in the single-chain bound. Otherwise define

    E = sum of phi(t) for t in A dividing at least one d in M,
        counting each t once,                         if n is active,
    E = n-phi(n)-1,                                  otherwise.

Choose any gap d having an active prime-power divisor r^j and put
R=phi(d). Then the reset threshold is at most

    (n-1)^2 - (n-n/r-1) R + (n/D-1) E.                         (1)

For clarity the three costs behind (1) are as follows.

* If r does not divide the target size, the active order r^j is
  shared. The folded correlation modulo d misses d. The dense
  weights of length d-phi(d) in the [cheap sizes proof](chain-payment.md)
  give a positive gain within n-R letters.
* If D does not divide the size, the mask shares some active
  prime power. Otherwise the product of their cyclotomic polynomials
  divides the mask polynomial over the integers. Evaluation at one
  then forces divisibility by D. The full n placements with f
  give expansion within n letters by zero mean and nonzero correlation.
* Every size costs at most n+E. When n is active, take J to be the
  active orders all of whose multiples dividing n are active.
  The omitted active orders are precisely those counted in E:
  an inactive multiple of an active order is a gap. For K the sum
  of phi over J, the K+E consecutive placements of h of one common
  orientation span all its frequencies by rationality and Vandermonde.
  They are word imbalances through length K+E. The small grid
  theorem applies at e=E since J contains n, is upward closed and
  uses only two primes. When n is inactive, n itself is the unique
  maximal gap. The [top-order averaging proof](chain-payment.md)
  gives n+E regardless of the lower orders.

After one inverse collision charge sizes 2 through n-1 at most once.
The cheap sizes and the multiples of D are disjoint, giving (1).
A convenient sufficient condition is

    E <= (1-1/r) D R,                                          (2)

Indeed (n/D-1)(1-1/r)D = n-n/r-(1-1/r)D <= n-n/r-1
since r divides D.

## What zero margins cost

Suppose a gap d has no active prime-power divisor. Necessarily
d=P0 Q0 with P0 and Q0 nontrivial powers of p and q. Its nonzero
fold u is a P0 by Q0 array with all row and column sums zero.
Indeed both one-coordinate folds vanish. Within each last-digit
p by q block it is additive in the two digits: all proper Fourier
orders divide d/p or d/q, and the order d is absent.

Group columns by residue modulo Q0/q. If a group has a column
with no positive entries, that column is zero by its sum. In each
row group additivity then makes all rows identical on this column
group. Thus a group exhibiting any difference between two sibling
rows costs at least q positives. Such a difference is constant
across each column group. By zero row sums it must occur in at
least two groups if it occurs at all, costing at least 2q.

Otherwise every sibling row is repeated p times. A nonzero array
with zero row and column sums has at least two positive positions
after keeping just one copy of each row group: a positive entry
forces a negative in its row and then a positive in another row.
Thus at least 2p positions are positive. Negation gives the same
lower bound for negative positions. Folding cannot increase either
count. Consequently s<2p forces every gap to have a prime-power
divisor in P.

This last implication is sharp. At n=p^2 q use the product

    (1_{0 mod p} - 1_{1 mod p})(1_{0 mod q} - 1_{1 mod q}).

It has 2p entries of each sign, with only pq active and n a gap.
Adding one gives valid indegrees. This example concerns the
implication, not the truth of the reset bound at equality.

## Counting maximal gaps by replication

Write c_r for the number of active powers of r, for r=p,q.
Starting at the first active power of r, each fold modulo r^i
is nonzero. Each positive parent has a positive child. At an
inactive level all r children have equal values since the missing
primitive frequencies force period r^(i-1). Thus the positive
count multiplies by r at every such level. The same argument
works for negatives. Through the final level there are at most
floor(log_r s) inactive levels after the first active one.

Assign each maximal gap to a prime r for which it contains an
active power. Two maximal gaps assigned to r cannot have the
same r-exponent since they would be comparable. Hence

    |M| <= sum over r with c_r>0 of (c_r + floor(log_r s)).

For s<2p each logarithmic term is at most one. Put c=c_p+c_q.
Then |M|<=2c. Take d in M maximizing phi and choose any active
prime power r^j dividing it. Since phi(t)/t >= 8/15 for t|n,

    E <= sum over t in M of (t-phi(t)-1) <= (7/8)|M| R.

The first inequality counts all proper nonconstant divisors of
each maximal gap, including overlaps. It also covers the separate
definition of E when n is inactive. Now c>=1 and D>=3^c, so

    E/R <= 7c/4 <= (2/3) 3^c <= (1-1/r) D.

The middle inequality holds at c=1 and persists by induction.
This proves (2) and the theorem.

## An example beyond the sign bound and checks

At n=225 start with the difference of indicators of residues
0 and 1 modulo 3. Add +1 at 2,122 and -1 at 77,47. The new
rectangle is supported on residue 2 modulo 3, and its differences
75 and 45 isolate order 225. Thus A={3,225}, M={45,75},
D=3, E=2 and R=40. The budget applies with 77 sites of each sign.
As throughout, synchronization is assumed.

Run [the Python checker](check-multiple-gaps.py). It checks 12000
seeded imbalance samples, 990 repeated zero-margin arrays at n=45,
the two examples and abstract spectra in three divisor grids.
Abstract spectra need not be realizable. These finite checks do
not formalize the proof. The budget uses a single actual letter.
The general two-reflection problem and unrestricted conjecture
remain open here.
