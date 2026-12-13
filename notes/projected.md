# Short directed differences after removing letter frequencies

Consider complete automata on Z/n, n>=3, with two reflections whose
offsets differ by a unit. Scale the difference to one. Words act
in reading order. Write h_w for indegrees minus one and H_t for
the rational span of h_w through length t. Let A be the union of
the nonconstant Fourier orders detected by single letters. Write
E_A for the real Fourier space on these orders, and C_t for the
nonnegative cone of word imbalances through length t.

The [short-word covering criterion](covering.md) is not forced
by synchronization, even with a single nonpermutation letter,
active top order and exactly 2p sites of each sign. We give an
infinite family and a different expansion argument that applies
to it. The positive result allows any number of primes.

## A sufficient condition on the remaining frequencies

Suppose n belongs to A and p is its least prime factor. Assume
there are directed pairs (x,y) such that

    e_y - e_x belongs to C_p + E_A,

and the differences y-x together generate Z/n. Then every
nonempty proper target expands by inverse image within n letters.
Consequently the automaton synchronizes with threshold at most
(n-1)^2. We do not assume synchronization in this criterion.

Only the coefficients of actual word imbalances outside the
discarded space must come from a nonnegative combination. One
may check the condition by projecting off E_A first. This differs
from requiring a [directed boundary](directed-boundary.md) on
all masks. We use the [primitive projection lemma](sparse-grid.md)
to pay for length p without a count over target sizes.

**Proof.** Alternating the two reflections realizes L consecutive
offsets of common sign at cost at most L-1, using rotations for
odd L and reflections for even L. If a target shares any order
with A, a detecting letter followed by n such placements has a
nonzero list of gains with zero mean. Indeed rationality gives
every primitive frequency of the common order in both vectors,
so correlation survives either orientation. A positive gain costs
at most n.

Otherwise every placed indicator is orthogonal to E_A. Choose a
listed step r=y-x under which the target is not invariant. Such a
step exists by generation. For its indicator b the nonzero vector

    u(i) = b(i+r) - b(i)

has sum zero and misses order n. Hence it has at least p positive
entries by the primitive projection lemma. Reversing the step
gives the same count. Thus in either orientation at least p offsets
place x outside and y inside. Any n-p+1 consecutive offsets hit
one of them. On that pullback the E_A term pairs to zero, so an
actual word through length p has positive gain. Including the
placement costs at most n-p+p. A singular letter exists since
A is nonempty. Start with an inverse collision and expand at most
n-2 more times.

## A unit step without top activity

For nonempty A, a single unit step with e_y-e_x in C_2+E_A
already gives the square, even if n is absent from A. Let m be
the lcm of A. A target missing A needs at most n+1 letters by
the same argument with all n placements. Two directed changes
suffice for cost n. If there is only one, the target is an interval
along the unit step. Its geometric sum at primitive order t>1
vanishes exactly when t divides its size. Hence the extra step
is needed only at multiples of m. If m=n this finishes the proof.

For m<n at most one size needs the extra step. Indeed placements
through length n-2 give n-1 consecutive starts in one orientation
and n-2 in the other, by alternating reflections. For the step
r=y-x an interval of size k has a unique rise at u and a unique
fall at u+kr. Rotations seek the rise using the image of x,
reflections the fall using the image of y. If both fail then one
start is fixed and the other lies in a fixed pair of consecutive
residues. Thus kr has at most two consecutive possible residues
as in the [directed count](directed-boundary.md). Only one can
be divisible by m>=2, and r is a unit. The size n-1 always shares
an active order since its complement is a singleton. It costs at
most m by periodicity of each letter imbalance and m consecutive
placements. This pays for the single possible extra step even
when charging all sizes from 2 to n-1 after an inverse collision.

## An infinite obstruction to automatic covering

Let p<q be odd primes, P=p^a, Q=q^b, n=PQ. Choose

    d=p^i q^j < n,   2<=i<=a,   1<=j<=b,
    m=d/p,           L=(p-1)m+P+Q.

Use reflections L-x and L+1-x. The third and last letter f acts
as follows for t=0,m,...,(p-1)m:

    t+Q -> t,      t+P -> t+P+Q.

Exchange 0 and 1 as inputs (f(0)=1, f(1)=0) and fix all other
unspecified inputs. The four lists of sites t,t+P,t+Q,t+P+Q are
disjoint: reduce modulo p to separate the Q shift, then note
that m has a q factor and P does not. Also 1 is not on any list.
All sites lie in [0,L] with L<n as verified below.

The imbalance has polynomial

    h(X) = (1-X^P)(1-X^Q) sum_{k=0}^{p-1} X^(km).

It has 2p sites of each sign. The first factors remove the pure
orders. The geometric factor removes orders dividing d but not m.
Hence A consists of all mixed orders except p^i q^l for 1<=l<=j.
In particular n is active. The gaps have no active prime-power
divisor, with largest gap d.

Before exchanging the two inputs, each negative site maps to
its paired positive site and every positive site is fixed.
Their pushforward contributions cancel. The exchange reroutes the
positive mass at zero to one, so

    h_(ff) = h_f + f_*h_f = h_f + e_1 - e_0.

Thus the projected criterion applies at length two. This proves
synchronization and the square directly.

**Why every upward selection fails at its deadline.** The largest
upward closed subset J of A consists of mixed orders not dividing d.
Put K=dim E_J. Counting the pure and constant frequencies and then
the mixed frequencies dividing d gives

    n-K = P+Q-1 + (p^i-1)(q^j-1),
    n-K-L = m-p^i-q^j > 0.

For the strict inequality divide by m: p/q^j + 1/p^(i-1)
is at most p/(p+2)+1/p < 1. This also proves L<n.

All vectors of H_1 are supported on [0,L]. The recurrence

    H_(t+1) = H_1 + sum_g g_* H_t

over letters follows from h_(wg)=h_g+g_*h_w. Through t=K
the support stays inside the cyclic interval

    [-floor((t-1)/2), L+ceil((t-1)/2)].

Indeed f maps [0,L] into itself and fixes its exterior. The two
reflections extend the indicated interval by one site in total
at the next round. At t=K its length L+K is strictly less than n.
Every vector therefore vanishes at a common site. No nonzero full
Fourier order space can be contained there, since it is translation
invariant. Any nonempty upward selection J' in A has dimension
K'<=K, so E_J' is not contained in H_K'. This refutes even the
necessary inclusion for that proof method. It does not contradict
the sufficient implication in the covering criterion.

## Checks and limits

Run [the checker](check-projected.py) with Python 3. It verifies
21 spectral examples and the two-step identity. Independent reverse
pair searches for n=135,189,225 reach all 9045,17766,25200 pairs,
respectively. At these sizes the union of propagated supports still
misses 1,5,1 sites at K=72,108,160. The checker also exhausts
nonconstant binary masks missing order n at n=9,12,15,16 and tests
all steps. These are finite regression checks, with no proof-assistant
formalization. The projected cone hypothesis is sufficient. We do
not deduce it from synchronization. The unrestricted two-reflection
problem and general Cerny conjecture remain open here.
