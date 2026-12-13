# The two-reflection bound in odd degree p²q

**Theorem.** Let p and q be distinct odd primes in either order and
n=p²q. A complete synchronizing automaton on Z/n containing two
reflection letters x ↦ A−x and x ↦ B−x with A−B a unit has reset
threshold at most (n−1)². All additional letters are unrestricted.

The [spectral reduction](residual-p2q.md) leaves the case where the
only active order is m=pq. Here an order is active if some single
letter has nonzero Fourier coefficient of that order in its indegrees
minus one. We prove the remaining case by tracking where a letter
sends the **space** of order-m imbalances. No early detection of
order n by an actual word is assumed.

For clarity, the earlier reduction uses the [order p](prime-anchor.md)
and [order q](second-prime.md) results if either prime is active.
When neither is active, an active n is handled by the rectangle
and coprime cover arguments, and an inactive n with p² active by
the short positive test at n. See the Reduction section of the
linked note. Only its reduction and size count are needed below.

## Setup

Put P=p², F=φ(m)=(p−1)(q−1), and D=n−φ(n)=P+m−p.
Let E_d be the real space supported at the primitive frequencies of
order d. Use the ordinary inner product on functions on Z/n. The
pushforward f_* adds the entries over each fibre and is adjoint to
the pullback f*. Write h_f=f_*1−1, also for word transformations.
All h_f for letters belong to E_m and some are nonzero. A rational
vector detecting d has every primitive frequency of that order by
cyclotomic irreducibility.

A word expands a target S when its inverse image has larger size.
Writing letters in reading order, the gain for f followed by a
placement g is the inner product of h_f with g*1_S. Rescale so
A−B=1. For L consecutive offsets of a common sign we use placements
x ↦ ±x+j of length at most L−1. For odd L use rotations in both
directions, and for even L use the alternating reflections of odd
lengths through L−1. The starting offset is immaterial below.

**First saving.** Every target detecting m expands within m−1.
Indeed, use a letter with nonzero h_f. For either sign the correlation
as a function of offset is nonzero and supported at order m. On Z/m
it has zero row and column sums on the p by q grid. It has at least
two positive entries: with just one, every other row would vanish
by its zero sum, and then all column sums force the last row to
vanish. Hence m−1 consecutive offsets suffice, including the cost
of the letter in the stated bound.

## Transferring an order by one letter

Call r a destination if the projection of f_* E_m on E_r is nonzero
for some letter f. There is a destination other than m. Otherwise
every word imbalance belongs to E_m by h_(wf)=f_*h_w+h_f, whereas
a reset has imbalance n times a point mass minus one. Order one
is impossible since pushforward preserves the sum.

Let S miss m but detect a destination r, and choose its witnessing
letter f. Take v in E_m with f_*v detecting r. For either sign the
sequence

    b(j) = sum_y (f_*v)(y) 1_S(±y+j)

is nonzero by Fourier correlation, since S detects all primitive
frequencies of order r. If the sequence has at most L supported
frequencies, every interval of L consecutive offsets has a nonzero
entry: the evaluation matrix on the distinct frequencies is a
Vandermonde matrix up to nonzero column factors.

Choose such an offset among the length L−1 placements. Pulling S
back through f followed by that placement costs at most L letters.
This preserves its size since S misses m. The new indicator has
nonzero inner product with v, so detects m. Prepending an expansion
of that new target gives total cost at most

    L + m − 1.                                                (1)

The test vector v need not be a reachable imbalance. It certifies
a nonzero coefficient of the intermediate binary target. The final
expansion uses an actual letter imbalance.

## Case 1. Order n is a destination

For a target detecting n and missing m use L=n−F−1 in (1), since
both the constant and all order-m frequencies are absent from b.
The total cost is at most n+p+q−3.

If S misses both n and m, it is a sum of functions modulo P and
modulo q. A binary sum on independent coordinates uses at most one
coordinate. For a target of least period P the centred translates
have dimension at least φ(P). The P uniform placements and dimension
growth therefore cost at most n+P−1−φ(P)=n+p−1. Prime periods cost
at most n by the same argument. See the [averaging proof](prime-power.md).

The [size count](residual-p2q.md) gives F sizes where every target
detects m, including size one. Indeed a mask missing m folds to an
additive nonnegative integer array modulo pq, so both its size and
the complementary size must be representable as px+qy for nonnegative
integers x,y. There are F/2 gaps, all below m, and their complements
give F/2 more.

Start with a singleton and an inverse collision step. Charge every
size from 2 through n−1 even if skipped. Relative to n steps per size,
the saving covers the expense because

    (F−1)(n−m+1) ≥ (n−F−1)(p+q−3).

It suffices that (p−1)(pq−p−q) ≥ p(p+q−3). For p ≥ 5 the difference
increases with q and is p²−5p+3 at q=3. For p=3 this suffices when
q ≥ 7. For (3,5) the original inequality reads 217 ≥ 180.

## Case 2. Order n is not a destination

Fix a destination r other than m. It is p, P or q. Write s for the
underlying prime. Every size not divisible by s forces order r by
evaluation of the prime-power cyclotomic polynomial at one. Now b
also misses order n. Thus L=P+q−2 suffices, counting the primitive
frequencies at p,P,q. Formula (1), or the first saving for targets
already detecting m, gives cost at most n−G where

    G = n−m−P−q+3.

At any other size use the general cost n+D−1. For a target detecting
n its centred translates have rank at least φ(n), so n uniform
placements and at most n−φ(n) rounds of dimension growth suffice.
For a target missing n the earlier m test or the single-coordinate
argument applies. In each averaging application the growing span
cannot stabilize in the zero-sum hyperplane, since a reset sends
a placed centred indicator to a nonzero constant. Averaging over
the same placements then gives positive gain.

There are n−n/s−1 saving sizes and n/s−1 other sizes after the initial
step. The first count is at least twice the second. Moreover

    2G−(D−1) = (2p²−3p−2)q − 3p²+p+7
              ≥ 3p²−8p+1 > 0

by q ≥ 3. The savings therefore suffice in this case too. Prepending
the expanding words gives a reset within 1+n(n−2)=(n−1)².

## Verification and limits

Run [the checker](check-transfer-p2q.py) with Python 3.10+. It checks
both budgets on 8,742 ordered distinct odd prime pairs below 501.
The first budget has slack 37 and 97 in degrees 45 and 75. At degrees
45,75,63,147 it checks transfer on two maps using exact divisor
inversion for Fourier support, both signs and all cyclic starting
offsets on selected binary targets. The block permutation tests
only the local lower-order transfer, with no claim that it alone
produces a synchronizing example. The linked reduction and prime
order notes have their own finite checks.

This is a paper proof, without proof-assistant verification. It uses
the averaging method of [Arnold and Steinberg](https://doi.org/10.1016/j.tcs.2006.02.003).
No priority claim is made. The sufficient first-detection deadline
in the reduction need not be established for this proof. Higher
exponents, unrestricted reflection degrees and the general Černý
conjecture remain open here.
