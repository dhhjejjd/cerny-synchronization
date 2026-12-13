# Short word imbalances compensate for arbitrary staircase width

Use the [paired-order setting](paired-orders.md): a synchronizing
complete automaton on Z/n, n=p^a q^b with primes p<q, a,b ≥ 1,
two reflection letters with offsets differing by a unit, and both
prime orders active. For a word w put

    h_w(y) = |{x : xw=y}| − 1,
    H_s = span over Q of h_w for |w| ≤ s.

**Theorem.** Put t = floor(φ(n)/q). If dim H_t ≥ 2t, the reset
threshold is at most (n−1)². There is no width or exponent restriction.

**Two-letter test.** For b ≥ 2 it suffices that some letter detect
order n and another detect order n/q while vanishing at order n.
Detection means a nonzero Fourier coefficient of the imbalance.
The first letter may also detect n/q. The roles of these orders in
the triangular test can be interchanged, with the vanishing condition
then imposed at n/q.

The point is to combine initial dimension on the target side with
dimension already available on the word side. This avoids the
[obstruction to optimizing placement weights alone](sector-obstruction.md).
The rank condition is sufficient and is not proved automatic.

## A two-sided dimension count

Suppose a positive weighted list of placements of length at most l
averages the pullbacks of a centred target to zero. Let their span
have dimension k. For integers s,h with h ≤ dim H_s and k+h ≤ n,
the target expands within

    l + n − k − h + s.

Indeed let E_i span the placed columns pulled back further by all
words of length at most i. If no expansion occurs through the stated
bound, take i = n−k−h. Every column generating E_i has zero sum and
is orthogonal to H_s. For each fixed prefix, averaging the placed
columns gives zero, so absence of a positive sum forces all sums
to vanish. This also applies after prepending any word of length at
most s, whose effect on the sum is the pairing with its imbalance.

Thus dim E_i ≤ n−1−h since all imbalances have zero sum. Yet every
round must increase dimension until a nonzero sum occurs. Otherwise
invariance under all letter pullbacks would contradict a reset
sending a placed column to a nonzero constant. Hence dim E_i ≥ k+i,
a contradiction. This refines the [averaging argument](https://doi.org/10.1016/j.tcs.2006.02.003)
by reserving h independent constraints in advance.

For computation H_0=0 and H_(s+1) is the sum of H_1 and the images
of H_s under the letter pushforwards, by h_(wf)=h_f+f_*h_w.
Thus one can use rational subspace iteration without listing words.

## How much must be recovered?

Use M,A,B,R and the staircase length L(J) from the
[paired-order proof](paired-orders.md). Specifically M,A,B are the
maxima of φ(d) for inactive d divisible by pq,p,q respectively,
or zero for an empty list, and

    R = (pq−1)M + (p−1)(A−M) + (q−1)(B−M).

For an antichain J of inactive orders greater than one, let L(J)
count the union of their root sets, including one. Its expense is
u(J) = L(J)−1−sum_{d in J} φ(d). We claim

    u(J) ≤ R + floor(φ(n)/q).                              (1)

List the mixed orders in J as d_1,...,d_r in increasing p-exponent
and decreasing q-exponent. Dropping gcd subtractions in L gives

    u(J) ≤ A/(p−1) + B/(q−1) + C sum_i φ(d_i),
    C = (p+q−1)/((p−1)(q−1)) ≤ 2.

The increments from A−M and B−M are paid by R. The rest of R after
paying the pure terms covers at least (7/4) C M since
pq−1−1/(p−1)−1/(q−1) ≥ 7/2. With at most one mixed order this
already suffices. Otherwise pay the first mixed term in full and
three quarters of the second one. Because the exponents are
strictly ordered and both positive,

    φ(d_i) ≤ φ(n) / (p^(r−i) q^(i−1)).

The unpaid part is at most 2φ(n) F_r, where

    F_2 = 1/(4q),    F_(r+1) = F_r/p + 1/q^r.

This follows by summing the bounds for i from 3 to r with a
quarter weight at i=2. Directly F_3 = 1/(4pq)+1/q² ≤ 1/(2q).
For r ≥ 3 the same inequality persists since
1/(2pq)+1/q³ ≤ 1/(2q). Integrality yields (1).

## Applying the count

At sizes divisible by pq it suffices to expand within n+R. The
[previous size count](paired-orders.md) pays for these excesses
using the savings on other sizes. A target sharing an active order
already costs at most n. Otherwise let J be the maximal orders of
its nonconstant support. The staircase placements cost L(J)−1,
average the centred target to zero and span k ≥ sum φ(d) over J.
For u(J) ≤ R ordinary dimension growth suffices.

If u(J)>R there are at least two mixed orders, so n is absent
from J. Thus k ≤ L(J)−1 ≤ n−φ(n)−1. We may use h=2t and s=t
in the two-sided count, since 2t ≤ φ(n). The expansion cost is
at most n+u(J)−t ≤ n+R by (1). This proves the theorem. In fact
it suffices to have dim H_s ≥ 2s at s = max(0, max_J u(J)−R),
taking zero if there are no such antichains.

For the two-letter test take t consecutive placements of a common
sign at cost ≤ t−1 after each letter. They give t shifted imbalances
per letter, possibly reflected. Project a relation onto order n.
The first t columns are independent there by Vandermonde evaluation
on φ(n) frequencies, and the other letter contributes zero. Now
project onto order n/q, where φ(n/q)=φ(n)/q as b ≥ 2. The remaining
t columns are independent too. This proves the rank hypothesis.

## Examples and checks

The [sector family](sector-obstruction.md) has letters supported
separately at orders n and n/3 for at least three branches: neither
order divides a selected product since the largest 2-part occurs
only with the smallest 3-part. For clarity the exponent gap of the
3-parts at the extremes exceeds one: the 2-parts differ by a factor
at least four when there are three branches, and the product ratio
is below 5/4. We use the conclusion for at least three branches.
Thus the test covers the unbounded averaging obstruction. The family
also has simpler shortcuts using its freely assigned inputs.

A separate example where the previous arithmetic test fails uses
six orders 2^(2+8i) 3^(2+5(5−i)) for i=0,...,5 and their lcm n.
Take exactly these as inactive orders. This is realizable by the
[single-order imbalances](sector-obstruction.md) for all other
nonconstant orders, with all input assignments at order two to
ensure synchronization. Here u(J)−R = 72,870,244,035,299 for the
six-element list. The two-letter test applies.

Run [the checker](check-word-growth.py) with Python 3.10+. It checks
194,404 antichains in four exponent grids, the six-order gap and
rank witnesses modulo 101 in degrees 18,36,54,72,108. These finite
checks do not formalize the proof. No priority claim is made. Slow
growth of the word imbalance spaces and inactive prime orders are
not covered in general.
