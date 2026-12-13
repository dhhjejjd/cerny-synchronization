# A quadratic cost even when sizes share features

Consider the classical Cerny automaton in the [shared-feature
model](shared.md). The cycle adds one modulo n and the other
letter sends n-1 to 0 and fixes the other states. Let F be the
coordinate function space on sets of sizes 2 through n-1, and A
the functions affine in membership bits separately at each size.
Write b for the dimension of F modulo its intersection with A.

**Theorem.** For n >= 3 every successful inverse-set test of rank
at most n(n-2), over any field, satisfies

    2b >= floor(n^2/4) - n + 1.

The [separate construction](nonlinear.md) gives an upper bound
of floor(n^2/4) - n + 1 on the minimum. Thus sharing across all
sizes can save at most half the nonlinear cost at the tight rank.
The earlier lower bounds for individual sizes alone would give
only a linear lower bound on b by taking their maximum.

## Adjacent phases

Use the schedule obtained from the vectors in [the scheduling
lemma](shared.md). An unpaid round uses affine separation from
the remaining nonready masks. A paid round can take every ready
mask. Readiness requires an inverse successor certified strictly
earlier, starting with only the full mask certified. At most b
rounds are paid. This direction works over every field.

Number bits starting at state n-1, then states 0 through n-2.
Inverse g shifts left cyclically and inverse f copies bit 1 to
bit 0. Write I_i for a cyclic interval of k ones starting at i.
By the forced visits in the scheduling lemma, the whole budget
is used. Phases run from k=n-1 down to 2, each certifying the
intervals of its size in order 1,2,...,n-1,0, one per round.
Write

    h = n-k,   m = min(k,h),   T = (h-1)n + 1.

Phase k starts at absolute round T. Let P_k count paid rounds
in that phase. For m >= 2 we prove the stronger rule

    either the first m-1 rounds of phase k are all paid,
    or at least m rounds AFTER the first in phase k+1 are paid.

When k divides n the first alternative is mandatory. In particular
P_k + P_(k+1) >= m-1. Summing over 2 <= k <= n-2 counts each
paid round at most twice and gives the theorem.

## A clock for a run of zeros

If L consecutive zeros end at bit e (0 <= e < n), reaching the
full mask requires at least e + (L-1)(n-1) shifts. Follow the bits
in a rotating frame. A site can change only when aligned with
bit 0, and its new value comes from its right neighbor. The end
of the run must first become one, then the preceding site, and
so on. The end needs at least e shifts to align, and each next
site needs at least n-1 further shifts. Also each initially zero
site needs at least one copy. These bounds add. They apply to
readiness as well as certification, by tracing the inverse steps
through earlier certificates.

Let J(i,r) be the run of k+1 ones starting at i with the site
i+r removed, 1 <= r < k, with indices cyclic. All I_i need at
least T steps by the clock with L=h. In fact I_i for i>=1
needs T+i-1 steps and I_0 needs T+n-1. Each J(0,r) needs at
least T steps by L=h-1, e=n-1 and h copies.

Consequently before T every certification at size k costs a paid
round. Indeed all intervals and all J(0,r) are then nonready.
For an affine function with coefficients c_i vanishing on these
masks, consecutive intervals give c_i=c_(i+k) modulo cyclic
indexing. Comparing J(0,r) with I_0 gives c_r=c_k. Thus the
coefficients are constant and the function vanishes throughout
the slice. No division in the field is needed.

## The missing site

Fix 1 <= t < m and suppose that round T+t-1 is unpaid. A separating
affine function must detect I_t and vanish on I_(t+1) through
I_n=I_0, all still nonready. Hence

    c_t != c_(t+k),    c_i = c_((i+k) mod n) for t < i < n.

Put s=t+m and r=abs(h-k) mod k in the range 0 through k-1.
The latter equalities identify the two coefficients in the
inequality with c_s and c_(s+r), in some order. Indeed c_t
equals c_(h+t). For h <= k we have s=h+t and s+r=k+t.
For h > k start at h+t and subtract k repeatedly until reaching
[s,s+k-1], where s=k+t. Every subtraction lands above t and
preserves the coefficient. In both cases s+r <= n-1.

If r=0 this is impossible, covering exactly k dividing n.
Otherwise J(s,r) must be ready or already certified. Subtracting
I_(s+1) from J(s,r) exchanges s+r for s, so the separating
function cannot vanish on J(s,r).

## Where the cost falls

Trace a witness for J(s,r) by time T+t-1, allowing the first
step to use readiness alone. Shifts lead down through J(i,r)
for i=s,...,1. For i>=2 the copy fixes the mask except at i=h.
Indeed the hole stays in the ordinary tail at i+r < n and
cannot affect bits 0 or 1. At i=h copying produces zeros at
0 through h-1 plus the hole. By the clock this successor needs
at least (h-1)+(h-1)(n-1)+h+1 steps, already too late.

At i=1 shifting to J(0,r) is also too late, since that would
require T+s steps in total and s>t. Copying instead leads to
the size k+1 mask J(0,r+1) in that larger size. It needs at
least T-n steps by the same clock (when h=2 this bound is 1,
from the single hole).

Thus the s distinct masks indexed 1 through s require strictly
increasing rounds after T-n, ending by T+t-1. Only the last may
use mere readiness. At most t of the rounds lie in phase k.
The other at least s-t=m are actual size k certifications before
T, hence paid, strictly after the first round of phase k+1.
This proves the rule.

## Checks and limits

[Run the checker](check-windows2.py) with Python 3.10+. For n=3
through 15 it builds the full inverse graph and computes distances
by reverse breadth-first search. A second recurrence allows all
other sizes as early as their distances permit and minimizes the
number of size k visits in the claimed window along a single path.
It checks the coefficient identifications by equivalence classes.
The final columns give a lower bound from the weaker count-only
rule and the construction cost. For n=15 these are 27 and 42.
This finite verification is not a formal proof.

The [later proof](exactshare.md) shows the full cost is necessary.
The argument concerns the complexity of this certificate for the
classical family. It gives no new reset bound for arbitrary automata.
