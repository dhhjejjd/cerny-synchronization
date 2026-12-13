# A two-period budget when inactive orders have full lcm

Let a synchronizing complete automaton on Z/n contain two reflection
letters x ↦ A−x and x ↦ B−x with A−B a unit. Write h_f(y) for the
indegree of y under letter f minus one. An order d > 1 dividing n is
active if some h_f has a nonzero Fourier coefficient of order d.
Rationality gives all primitive frequencies of that order.

The [folded budget](folded-budget.md) can charge n−2 extra steps at
each exceptional size when the inactive orders have lcm n. We reduce
this to n/p−1 under a two-period support condition. The periods can
overlap and a missed target need not factor through either one alone.

## Theorem

Write n = qP with P = p^a, p an odd prime, a ≥ 2, q ≥ 2 coprime
to p. Set e = n/p and g = P/p. Assume

* P is inactive and at least one smaller positive power of p is active.
* Every order dividing n that divides neither P nor e is active.

Then the reset threshold is at most

    (n−1)² − (n−e−1)(P−g) + (e−1)².

In particular the Černý bound holds if q ≤ (p−1)². There is no
primality condition on q, no prescribed rank, and no requirement
that the same letter detect the different active orders.

## A weighted placement lemma

For any divisors d,b of n let c = gcd(d,b). If a proper nonempty
target S has nonconstant Fourier support only at orders dividing d
or b, let k be the dimension of the span of all centred translates.
Then S expands by inverse image in at most

    n − k + d + b − c − 1

steps. Here k counts individual nonzero nonconstant frequencies.

Indeed write [u](X) = 1 + X + ... + X^(u−1). Use the coefficients of

    [d](X) [b/c](X^c)

as weights. They are positive at every exponent through d+b−c−1,
since the intervals of length d start c apart. Each nontrivial d-th
root is a zero of the first factor. A b-th root not covered this way
has c-th power different from one and is killed by the second factor.

Rescale A−B to one. For L = d+b−c we can realize L consecutive offsets
of a common sign x ↦ ±x+i in at most L−1 steps. For odd L use both
directions of rotation, for even L use alternating reflections of
odd lengths through L−1 starting with either generator. Reversal and
offset translation preserve the zero conditions. The resulting
centred columns have weighted average zero and span dimension k.
Indeed k ≤ L−1 by counting the union of the two root sets without
one, and k consecutive offsets give a Vandermonde matrix on the
supported frequencies. Reflection just permutes those frequencies.

Prepend words of increasing length to the placements. The span must
grow at each round while contained in the zero-sum hyperplane.
Stabilization would give an invariant subspace there, whereas a
reset sends an initial centred column to a nonzero constant. Within
n−k rounds some column has nonzero sum. For its prefix the weighted
average is still zero, so some placement gives positive sum. This
proves the lemma by the [Arnold–Steinberg averaging argument](https://doi.org/10.1016/j.tcs.2006.02.003).
The dense weights are important for the dimension count.

## Paying for the exceptional sizes

For a size not divisible by p, the mask of S has every p-power order
dividing P. Vanishing at one would give a cyclotomic factor taking
value p at one. Choose a letter detecting an active smaller p-power.
Its imbalance folded modulo P has period dividing g, since order P
is absent. The [folded placement argument](folded-budget.md) gives
cost at most n−P+g. Explicitly, for either sign the gain as a function
of offset sums modulo P to a nonzero mean-zero g-periodic function.
It is positive on an entire class modulo g. Omitting P−g consecutive
offsets leaves all lifts of at least one positive residue modulo P.

For a size divisible by p, any target sharing an active order expands
within n by ordinary correlation over all offsets. Otherwise its
support lies in the union for P and e. If order P occurs in the
target, then k ≥ φ(P) = P−g. Applying the lemma with d=P and b=e
gives cost at most n+e−1. If P does not occur, all orders divide e
and the lemma with d=b=e and k ≥ 1 gives at most n+e−2.

Take a first inverse collision step from a singleton. Among sizes
2 through n−1 there are n−e−1 nonmultiples of p and e−1 multiples.
Sizes grow strictly and charging skipped sizes only increases the
budget. This gives the formula. Since n−e−1 ≥ (p−1)(e−1) and
P−g = (p−1)g, the saving covers the extra cost when
(p−1)²g ≥ e = qg.

## A full-lcm family and a finite check

Take q=2, p=3 and P=3^a for any a ≥ 2. Start h with the repeating
pattern (1,−1,0). Add the coefficients of

    X² (1−X^(2g)) (1−X^P).

The four modified positions are distinct and originally zero. Thus
1+h gives legitimate indegrees. The repeating part detects exactly
order 3. The added part detects exactly order 2P, since every proper
divisor divides 2g or P. The inactive orders include P and 2g, with
lcm n. Add the reflections −x and 1−x and the transposition (0 1).
The generated adjacent swaps allow any pair to be moved to a collision.

At n=18 the active orders are 3 and 18. The earlier full-lcm budget
has maximum folded saving 6 on the eleven nonmultiples of 3 from 2
through 17 (folds 3,6,9,18 save 0,3,6,0). It gives 289−66+80=303.
The present estimate gives 289−66+25=248.

Run [the checker](check-two-period-budget.py) with Python 3.10+.
Assigning outputs in increasing order with the indicated multiplicities,
the exact reset threshold is 15. Reverse subset BFS on all 262,142
proper nonempty targets gives maximum expansion lengths 12 and 13
for nonmultiples and multiples of three respectively, against bounds
12 and 23. The script also checks the weights for all 2 ≤ d,b ≤ 50
and samples the budget arithmetic. These checks do not formalize the
paper proof. No priority claim is made. Inactive orders outside this
two-period cover and the unrestricted reflection problem remain to
be treated in general.
