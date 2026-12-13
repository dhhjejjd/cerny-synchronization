# Covering lower orders with other short words

Let n=p^a q^b for distinct odd primes p<q and positive a,b.
Assume a complete synchronizing automaton on Z/n with two reflection
letters whose offsets differ by a unit. For a word w let h_w be its
indegrees minus one, H_s the rational span of these vectors through
length s, and A(v) the nonconstant Fourier orders of a rational
zero-sum vector v. Write E_T for the space of orders in T, using
complexification throughout, and dim(T) for the sum of phi over T.

## A sufficient condition without any sign restriction

Select a letter with imbalance h detecting n. Let J be any upward
closed subset of A(h) containing n, and put K=dim(J). For each order
in A(h) outside J suppose there is a rational vector v in H_s
detecting that order and satisfying

    s + dim(A(v)) - 1 <= K.                                    (1)

Different orders may use different witnesses and lengths. Then
every nonempty proper target expands by inverse image within n
letters. In particular the reset threshold is at most (n-1)^2.

A convenient uniform version uses any witnesses missing order n in

    H_(2 phi(n) - n + 2).

Indeed their support dimension is at most n-1-phi(n), and K is at
least phi(n). The deadline is positive since phi(n)/n >= 8/15.
In particular other letters missing n suffice if together they
detect every required order. The witnesses may also contain orders
absent from h.

**Proof.** The two reflections give L consecutive offsets of common
orientation at cost L-1 after normalizing the unit difference.
Use centred rotations for odd L and alternating reflections for
even L. A permutation suffix pushes h_w to the new word imbalance.
By rationality all primitive frequencies of each detected order
occur, and reversal preserves this frequency set. Taking
L=dim(A(v)), the placements of v span E_A(v) by Vandermonde
evaluation. Thus (1) puts the entire space of discarded orders
E_(A(h) minus J) inside H_K.

Now take K placements of h through length K including its letter.
Their projections onto E_J are independent by the same argument.
Their discarded parts are already in H_K and can be subtracted
there. This is a span calculation, with no assertion that signed
subtraction is an expanding word. We have E_J contained in H_K,
and every order in J is detected by the original letter. The
[small invariant grid theorem](small-grid.md) applies with e=0,
since every minimal order uses at most two primes. One inverse
collision followed by at most n-2 expansions proves the square.

For a variant take J upward closed in the union of several letter
supports, with K=dim(J). If for each selected letter every order
outside J has a witness as above, the same proof works: after
subtraction the K placements of each letter span the part of J
it detects. Their sum covers J. No single letter need detect all J.

## The shape of gaps just beyond the sign threshold

Call d a gap of h if order d is absent but the fold modulo d
(sum over residue classes) is nonzero. Suppose the smaller of
the positive and negative site counts is

    s0 < min(3p,2q).

Consider only gaps with no detected prime-power divisor. If any
exist they form one chain. More precisely the largest is d=p^i q^j,
and for some 0<=u<i-1, 0<=v<j the detected divisors of d are exactly

    p^k q^l,    u<k<i,   v<l<=j.                               (2)

The gaps of this type are exactly p^i q^l for v<l<=j.
At the first possible count s0=2p this includes the exceptional
example of [the previous threshold](multiple-gaps.md).

**Proof.** Negate h if needed to count its positive sites.
As in the [zero-margin argument](multiple-gaps.md), the fold of
any such gap has zero row and column sums in CRT coordinates,
and each last-digit block is additive. If two sibling rows differ,
the difference is constant across each sibling column group.
It must be nonzero on at least two groups by the row sums. Each
of those groups needs a positive site in every column, since a
column without one is zero by its sum. That costs at least 2q.
Thus each row is repeated p times. Keeping one copy leaves a
nonzero zero-margin array with fewer than three positive entries.
It has exactly two, in distinct rows and columns. All other rows
and columns vanish by their sums. Hence it is a scalar times
a two-by-two alternating rectangle.

For a gap of exponents i,j the positive sites therefore project
onto at least 2p distinct rows modulo p^i. For another such gap
with larger p-exponent, at least 2p original positive sites are
confined to two rows modulo p^i by repetition at that larger level.
Even with the remaining s0-2p sites this gives at most
2+s0-2p < 2p rows, impossible. Thus i is fixed and the gaps
are comparable.

Take the largest gap. In the reduced rectangle modulo p^(i-1)
and q^j let u,v be the respective valuations of its nonzero row
and column differences. Each point difference detects exactly
the orders above its valuation on that axis. Repetition removes
the top p level. The tensor product gives (2), and listing the
nonzero folds at level i proves the chain assertion.

**Application.** Suppose h detects n but no prime powers, with
the sign count above. If there are gaps, all are of the type
just described and the largest d is proper. Removing exactly (2)
from A(h) leaves an upward closed J containing n: a missing
multiple of any detected order would be a gap. Thus it suffices
to cover just the rectangle (2) by witnesses in (1). This is
conditional. The sign count alone does not supply those witnesses.

## An infinite family and checks

For a,b>=2 let B_t(z) denote the periodic vector modulo t
with signs +,-,-,+ at z, z+t/3, z+t/5, z+t/3+t/5, respectively,
for t divisible by 15. Set n=3^a 5^b and use two letters with

    h = B_15(0) + B_n(1),     g = B_15(0) + B_45(1).

For t=45,n the second summand is confined to residue 1 modulo 3,
disjoint from the first summand. Both give valid indegrees after
adding one. Each B_t detects precisely t, by its two differences.
The union of detected orders {15,45,n} misses 75, so upward closure
fails even jointly. For J={n} the witness g covers order 15 of h
at cost 32. This works for every synchronizing realization with
the two reflections. One may ensure synchronization by adding
the swap (0 1) when the reflections are -x and 1-x: rotations
conjugate it to all adjacent swaps, allowing any pair to reach a
collision. The swap has zero imbalance.

Run [the checker](check-covering.py). For n=225 the sorted-output
realization with the two reflections needs no extra swap: reverse
pair search reaches all 25200 distinct pairs. The 120 placements
of each letter together have rank 152 modulo 1009, matching the
rational upper bound 120+8+24. The checker also verifies nine
spectral instances and 990 repeated zero-margin arrays at n=45,
including 60 at the rectangle threshold. These finite tests are
not a proof-assistant formalization. The argument does not settle
the case of a lone uncovered gap or the general Cerny conjecture.
