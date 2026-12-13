# Free closure, arbitrary rank and a six-state separation

Removing the rank deadline from the [shared feature problem](shared.md)
leaves the exact classical cost unchanged. However even at six states
the classical cost is too low for a universal bound. We give the
whole rank versus cost curve of a second example. All results here
hold over every field.

## Free closure for any complete automaton

Assign vectors to masks of sizes 2 through n-1. Initially the full
mask alone is certified. A remaining mask is ready if some one-letter
inverse image is certified. The [vector test](global-cut.md) takes
all remaining masks outside the span of nonready remaining masks
in each simultaneous round. The goal is a certified letter fibre.
Write F for the space of coordinate functions and A for functions
affine in the membership bits separately at each size. Rank means
dim F and cost means dim F minus dim(F intersect A).

**Theorem.** Without a rank limit the minimum cost equals the number
of paid rounds of this algorithm.

1. Use free rounds to closure. A free round takes all masks separated
   from the nonready masks by functions in A.
2. If still unsuccessful, pay once to take all ready masks and repeat.
   A stall with no ready mask means infinite cost.

Both operations are monotone in the certified family, including masks
already taken. Consequently the closure after p payments contains
everything obtainable with at most p payments, by induction between
successive payments. The [schedule lemma](shared.md) converts a vector
test to a schedule with no more payments than its cost. Conversely
include a basis of A and one indicator of the newly taken family per
paid round. This simulates the schedule by monotonicity. The lack of
a rank limit allows all of A even over a finite field. The same proof
works for any fixed baseline space.

In particular extra free rounds cannot improve a successful scheduled
cost if every scheduled payment occurs at free closure and success
first occurs after the last payment. This criterion does not require
an analysis of schedules with extra time.

## Classical family without a deadline

**Theorem.** For the cycle adding one modulo n and the letter sending
n-1 to 0 and fixing the other states, n>=3, the minimum cost at
arbitrary rank is

    floor(n^2/4)-n+1.

Use the [previous schedule](exactshare.md) at the tight rank.
Process sizes k=n-1 down to 2 in phases of n rounds each. Write
h=n-k, m=min(k,h), M=max(k,h), T=(h-1)n+1. Pay the first m-1
rounds of the phase and take free rounds thereafter. Always perform
the full operation at every size. By [the construction](nonlinear.md)
all k-sets are certified by the end of their phase. The forced
interval visits require the entire schedule before success.

We show that just before each payment no free round can add anything.
Number bits from physical state n-1, then 0 through n-2. Pullbacks
shift bits left cyclically or copy bit 1 into bit 0. As in
[the clock lemma](windows2.md), a run of q zeros ending at bit p
needs at least p+(q-1)(n-1) shifts, plus one copy per initially
zero bit in the whole mask. This applies already to readiness by
following earlier certificates. Before a size's phase all its
intervals and all runs of one extra site starting at zero with an
interior hole are nonready. These span the affine slice by comparing
successive intervals and moving the hole. Therefore earlier
certifications at that size must be paid. This deals with smaller
sizes. Larger sizes are finished.

Fix position 1 <= t < m within the current phase. Write I_i for the
interval of k ones starting at i, with I_n=I_0. The clock makes
I_(t+1) through I_n nonready at round T+t-1. We claim that all

    J_k(s,r) = the cyclic run of k+1 ones from s minus site s+r,
    M <= s <= n-2,    r=n-1-s

are also nonready. Here 1 <= r <= m-1. We include the timing
argument because the claim must exclude every free move, not just
one that detects the scheduled interval.

If ready or certified, trace its path to the full mask, assigning
strictly decreasing absolute round labels, the first possibly just
for readiness. Ignore self-loops. The path shifts through J_k(i,r)
down to i=1 and then copies to Y=J_(k+1)(0,r+1). Indeed for i>=2
the copy fixes the mask except at i=h, where it leaves h zeros
ending at h-1 plus a hole, already too late. A shift at 1 requires
T+s rounds via J_k(0,r), also too late.

By the clock Y needs at least T-n rounds (for h=2 it needs at
least one). At most t of the s labels before reaching Y on this
path lie in phase k. Hence Y is certified at position j of phase
k+1 and at least s-t positive payments follow j in that phase.
In particular h>=3, since phase n-1 has no payments.

Now trace Y through r more shifts. The copy fixes it until the
hole reaches bit 1. At shift l, 0 <= l <= r, the run of h-2 zeros
ends at n-1-l, giving earliest label T-n-l. None of these r+1
size k+1 labels can be before phase k+1. That would require payment
in the last r slots of phase k+2, whereas only the first
min(k+2,h-2)-1 positions there are paid and r<n/2. Thus j>=r+1.
Phase k+1 must have a payment at position at least

    j+s-t >= r+1+s-t = n-t > M.

Its paid prefix has length at most m. This proves the claim.

Let an affine function with coefficients c_i vanish on the nonready
masks. Comparing J_k(s,r) with I_(s+1) makes all coefficients
from M through n-1 equal. Consecutive intervals give

    c_i = c_((i+k) mod n) for t < i < n.

These equalities already propagate the common tail value everywhere.
If k=m, each index 1 through M-1 can be stepped forward by m to
the tail, except that a first step from i<=t is unavailable.
For these exceptional indices use c_i=c_(i+h) from the relation
at i+h, which is in the tail. Index zero uses the relation at h.
If h=m, the relations from indices i+h give c_i=c_(i+h)
whenever i+h<n, since h>t. Repeating reaches the tail from every
index. In both cases the function is constant on the slice and
vanishes on an interval. Thus no free move is possible. Free closure
proves the theorem without any time assumption on competing tests.

## A different extremal automaton

Take the [six-state example](tight-prices.md) in image-list notation

    a=(1,3,4,0,5,2),    b=(2,2,1,3,4,5).

**Finite theorem.** Its minimum cost as a function of the rank cap is

| Cap | below 24 | 24 | 25 | 26 or more |
|---|---|---|---|---|
| Cost | infeasible | 11 | 8 | 7 |

Both this automaton and the classical one have reset threshold 25.
For the displayed automaton the computation below also certifies the
threshold, since taking all ready masks is unrestricted inverse
search up to the final letter. A shortest path from a singleton
cannot return to a singleton before reaching the full mask, since
one could start there. The classical cost is only 4 even at cap 24.
Thus a universal construction restricted to the classical nonlinear
allowance fails even if given extra rank.

### Reproducible finite proof

Run [check-saturation.py](check-saturation.py) with Python 3.10+
and assertions enabled. For lower bounds the free move is relaxed
in a field-independent way. In each size start with the nonready
masks and close under x+y-z whenever the integer result is binary.
The augmented rows (1,x) obey the same identity over every field.
Thus no mask in this closure can be taken for free. Allow every
other remaining mask. The relaxed operation is monotone too.

At fixed elapsed time retain the least payment count per certified
family and discard any family dominated by a superset at no greater
cost. The recurrence tries both moves from each retained family.
It gives no success before round 24 and minima 11,8,7 at rounds
24,25,26. Relaxed free closure with no deadline also needs 7.
These lower bounds apply to vector tests by the schedule lemma.

For upper bounds the checker replays three schedules, with A for
the relaxed free move and P for a payment.

    AAAPPAAPPPPPPAAAAAPPPAAA
    AAAPPAAAAAAPPPPAAAPPAAAAA
    AAAPPAAAAAAPPAAPAAAPPAAAAA

For each free move and each size where it takes new masks it finds
an integer affine function zero on the nonready masks and equal to
1 or -1 on every newly taken mask. It searches coefficients in
{-1,0,1} and fixes the constant using one nonready mask, or uses
constant one if none exist. Combine across sizes into one coordinate
per round, using zero on idle sizes. Use an indicator for each paid
round. These coordinates simulate the schedules over every field.
This proves the upper bounds without a generic-field assumption.

For n=3 through 14 the checker also tests the classical obstruction
by augmented rank over the two-element field, even allowing every
ready set of the current size in its free positions. This is a
regression check on the general proof. No proof assistant was used.
The payment count alone does not bound the number of free rounds
at arbitrary rank. A universal square bound remains open.
