# Paying for a chain of missing orders

Let n=p^a q^b with distinct odd primes p<q and a,b positive.
A complete synchronizing automaton on Z/n has two reflection letters
whose offsets differ by a unit. All other letters are arbitrary.

**Theorem.** The reset threshold is at most (n-1)^2 if some singular
letter has at most p outputs of indegree at least two, or at most p
outputs of indegree zero. There is no restriction on the locations
of those outputs. In particular, the rank defect may be much larger
than p in the first case.

The strict inequality was covered by [few positive sites](sparse-grid.md).
At equality the [boundary lemma](boundary-line.md) left complete
lines. Here we allow them by charging different target sizes. We
do not claim expansion within n at every size.

## A more general single-letter test

Fix the singular letter f. Use only its imbalance h(y)=|f^-1(y)|-1
to define the active orders A. A divisor d>1 is active when some
primitive coefficient of order d is nonzero. Rationality gives the
whole orbit. Call a missing order d a gap if the fold of h modulo
d is nonzero. Equivalently d is inactive but has an active divisor,
since folding preserves exactly the frequencies of orders dividing d.

If there are no gaps, A is upward closed and the
[small invariant grid theorem](small-grid.md) applies with e=0:
the placements of h span the A-space as detailed below.

Otherwise it suffices that

1. some gap d is divisible by every gap, and
2. some prime power r^j dividing d is active.

These hypotheses alone imply the following bound, with F=phi(d):

    (n-1)^2 - (n-n/r-1) F + (n/r-1)(d-F-1).                 (1)

The test allows both pure and mixed d.

## Cheap sizes

For r not dividing k, a k-element target detects r^j. Otherwise
its mask polynomial is divisible over the integers by the
cyclotomic polynomial of order r^j, whose value at one is r.
Fold the correlation of h and the indicator modulo d, for either
orientation of the target. It is nonzero by the shared frequency,
has mean zero, and misses order d.

Use the [paired-order weights](paired-orders.md). Writing [m] for
1+X+...+X^(m-1), take [d/r] for a pure r-power and otherwise

    [d/p](X) [p](X^(d/(pq))).

The coefficients are positive on an interval of length d-F
and zero elsewhere. Every nonconstant proper order dividing d
is killed: in the mixed case the factors cover divisors of d/p
and the remaining proper divisors, respectively. Thus on every
such interval the folded gains have weighted sum zero. They cannot
all vanish there by Vandermonde on at most d-F-1 frequencies.
Some folded gain is positive. Any n-F consecutive offsets contain
all lifts of d-F consecutive residues, hence a positive actual gain.
After rescaling the unit difference to one, L consecutive placements
of one common sign cost at most L-1 via alternating reflections.
Including f gives cost at most n-F.

## Expensive sizes when d is proper

Let J consist of orders all of whose multiples among divisors of n
are active, including the order itself. Then n belongs to J since
it has an active divisor and cannot be a gap. J is upward closed.
Every order in A outside J divides a gap, hence properly divides d.
Consequently

    e = sum_{t in A outside J} phi(t) <= d-F-1.

Write K for the sum of phi over J. The K+e consecutive placements
of h of common orientation are independent by Vandermonde on all
its supported frequencies. Reflection preserves this frequency set.
Each placed vector is the imbalance of f followed by a permutation
word, of total length at most K+e. Their span thus contains the
J-space. Each order in J is detected by f itself, and every minimal
order uses at most two primes. The small invariant grid theorem with
this e gives expansion within n+e. Other letters may detect any orders.

## Expensive sizes when d=n

Here J is empty. If the target detects n, take all n placements
of its centred indicator. They average to zero and have span
dimension k' at least F. Otherwise take the d-F placements given
by the same dense polynomial above. They average to zero and have
span dimension k' at least one. In both cases the placement length
plus n-k' is at most n+(d-F-1).

Indeed each further round of pullbacks by all letters increases
the cumulative span until a column has nonzero sum. Stabilization
inside the zero-sum space contradicts a reset pulling the centred
indicator back to a nonzero constant (also for a placed indicator).
Thus n-k' rounds suffice. For the witnessing prefix the weighted
mean of the sums stays zero, giving a positive gain. This is the
usual [averaging argument](https://arxiv.org/abs/0910.0410).

Start with an inverse collision costing one. Charge every size
from 2 to n-1 once, even if skipped, since all costs are positive.
This yields (1), below the square because F/d >= 8/15 and r>=3.

## Why the sign count suffices

Use v=h or -h to count the smaller side. The actual gains throughout
the proof use h. For any gap t the nonzero fold of v has at most p
positive sites and misses its primitive order. The boundary lemma
forces its least prime to be p and all p original positive sites to
project bijectively onto one line modulo t, constant modulo t/p.
If p^i exactly divides t, every pair of positive sites has difference
divisible by p^(i-1) but not by p^i. Thus i is fixed across all gaps.
They form a chain p^i q^j, giving condition 1.

For the largest gap d the fold modulo d/p cannot vanish. If it did,
all negative mass would also lie on that same line modulo d, where
every entry of the fold is strictly positive, contradicting zero sum.
The fold modulo d/p therefore has exactly one positive site. Some
negative site differs from it modulo a prime-power factor of d/p.
Folding to that prime power keeps a positive entry, so some nonconstant
order dividing that power is active. This proves condition 2.

## Examples and verification

At n=225 put +1 on 0,15,30 and -1 on 3,18,78, zero elsewhere.
Adding one gives realizable indegrees. The active orders are
5,15,25,75,225. The only gap is 45, and 5 pays for it. At n=45
replace 78 by 33. Now the gap is the top order, requiring the
separate averaging argument. A pure gap occurs at n=225 with
+1 on 0,3,6 and -1 on 1,4,16. The sole gap is 9 and order 3
is active. Synchronization is a hypothesis.

Run [the checker](check-chain-payment.py) with Python 3. It checks
108500 disjoint balanced unit sign patterns at n=15 (20 with gaps),
36 mixed weight polynomials and the example spectra. These are
finite exact checks, with no proof-assistant formalization. The
sign-count statement uses a single letter because savings require
a positive gain for an actual word. The general two-reflection
problem and the unrestricted Cerny conjecture remain open here.
