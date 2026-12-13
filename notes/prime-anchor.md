# One active prime order in degree p^a q

Consider a synchronizing complete automaton on Z/n with reflection
letters x ↦ A₀−x and x ↦ B₀−x, where A₀−B₀ is a unit. The imbalance
h_f(y) of a letter f is its indegree at y minus one. Call an order
active if some imbalance has a nonzero Fourier coefficient of that
order. Rationality makes each primitive orbit occur in full.

**Theorem.** Let n = p^a q for distinct primes p,q, with p odd and
a ≥ 1. If order p is active then the reset threshold is at most
(n−1)². Equivalently, for some letter the numbers of inputs landing
in each residue class modulo p are not all equal.

There is no upper limit on the prime q, and order n may be inactive.
The [previous two-period theorem](two-period-budget.md) allowed
composite q and a different spectral hypothesis. Here the idea is
to use *each inactive order divisible by p* to shorten the expansion
at every size coprime to p. The largest of these savings pays for
all exceptional sizes.

## Parameters

Let I be the inactive divisors of n greater than one. Set

    B = max({φ(d) : d in I, p divides d} union {0}).

For a singleton or a pair of incomparable orders in I define

    L({d}) = d,       L({d,t}) = d+t−gcd(d,t).
    U = max of 0 and L(J)−1−sum_{d in J} φ(d) over these J.

We prove the bound

    (n−1)² − (n−n/p−1)B + (n/p−1)U.                         (1)

## A short positive test on a fold

Write [r](X) = 1 + X + ... + X^(r−1). For d in I divisible by p,
the following polynomial has strictly positive coefficients on
exactly the consecutive exponents 0 through d−φ(d)−1 and vanishes
at every nontrivial root whose order properly divides d.

    d = p^i       :  [p^(i−1)](X)
    d = p^i q     :  [p^i](X) [q](X^(p^(i−1))).

In the second case the two factors cover the nontrivial orders
dividing p^i and the remaining ones dividing p^(i−1)q. The intervals
of coefficients overlap or touch. Their union has the stated length.

Fix a letter detecting order p. For a target S of size not divisible
by p, its mask also detects order p by evaluation of the cyclotomic
factor at one. For either sign, the gains

    C(j) = sum_y h_f(y) 1_S(±y+j)

summed by residues j modulo d form a nonzero mean-zero function on
Z/d. Indeed its order-p coefficient survives by the correlation
identity and folding. Its order-d coefficients vanish by inactivity.
The displayed polynomial therefore gives weighted sum zero on every
interval of d−φ(d) consecutive residues. The values there cannot all
vanish since there are at most d−φ(d)−1 supported frequencies and
consecutive evaluations give a Vandermonde matrix. Hence one folded
gain in each such interval is positive.

Omit any φ(d) consecutive offsets from Z/n. The remaining offsets
contain all lifts of d−φ(d) consecutive residues modulo d. Some
actual gain there is positive. After rescaling A₀−B₀ to one, L consecutive
offsets of a common sign are available at cost L−1 by alternating
the reflections, using rotations for odd L and reflections for even L.
Taking L = n−φ(d) and including f gives a total cost at most n−φ(d).
Maximizing gives n−B. When B=0 the full correlation test costs n.

## Bounding the other sizes

Any target sharing an active order costs at most n by full correlation.
Otherwise take J to be the divisibility-maximal orders in its nonconstant
Fourier support. This is a nonempty antichain in I. It has size at
most two since the divisors split into the chains p^i and p^i q.

The [weighted placement lemma](two-period-budget.md) gives cost at
most n+L(J)−1−k, where k is the dimension of the centred translate
span. For a singleton use ordinary uniform placements modulo d.
For a pair use the dense weights [d](X)[t/c](X^c), c=gcd(d,t).
These placements average the centred indicator to zero and span all
k dimensions. Prepending letters can take at most n−k steps to leave
the zero-sum hyperplane by dimension growth and synchronization.
Averaging then gives a positive gain. Since k ≥ sum_{d in J} φ(d),
the cost is at most n+U.

## The arithmetic

We claim U ≤ (p−1)B.

* A singleton q contributes zero. A pure p-power d contributes
  d/p−1 ≤ B/(p−1).
* For a singleton t = p^i q with i ≥ 1, φ(t)/t ≥ 1/p since
  (p−1)(q−1) ≥ q, including p=3 and q=2. Hence
  t−1−φ(t) ≤ (p−1)B.
* An incomparable pair must have the form d=p^b and t=p^i q with
  0 ≤ i < b. For i=0 the excess is d/p. For i ≥ 1 it is

      d/p + (q−1)p^(i−1) − 1 = (φ(d)+φ(t))/(p−1) − 1.

  Both are at most (p−1)B as p ≥ 3.

Start with a singleton having at least two preimages under one letter.
Charge all sizes 2 through n−1, including skipped sizes, to get (1).
There are n−n/p−1 nonmultiples of p and n/p−1 multiples, and the
former count is at least (p−1) times the latter. This proves the
theorem. The averaging argument follows
[Arnold and Steinberg](https://doi.org/10.1016/j.tcs.2006.02.003).
No priority claim is made.

## Checks and limitations

Run [the Python checker](check-prime-anchor.py) with Python 3.10+.
It checks the weight identities and all 1,260 abstract activity patterns
with order p active for p in {3,5,7}, q in {2,3,5,7,11,17} distinct
from p, and a in {1,2,3}. Realizability is not assumed in that count.

For n=9q with q=2 or 5 use the repeating imbalance (1,−1,0) plus
the coefficients of X²(1−X^9)(1−X^(3q)). Assign outputs in increasing
order with these indegrees, adding one to each imbalance. Include
reflections −x and 1−x and the swap (0 1). Conjugates of the swap
give all adjacent swaps and hence synchronization. Exact Ramanujan
sums give active orders 3 and n.

| n | B | U | bound (1) | square |
|---|---|---|---|---|
| 18 | 6 | 3 | 238 | 289 |
| 45 | 8 | 6 | 1788 | 1936 |

Only in degree 18 the checker also runs reverse subset BFS. It finds
threshold 15 and maximum expansion lengths 12 and 13 on nonmultiples
and multiples of three, checking all 262,142 nonempty proper targets.
The proof has no proof-assistant formalization. The argument needs
an active order p to guarantee the folded gains. It does not settle
arbitrary imbalances or the unrestricted two-reflection problem.
