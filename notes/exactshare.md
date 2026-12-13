# Exact cost of shared nonlinear features on the classical family

For n >= 3 take the cycle adding one modulo n and the map sending
n-1 to 0 and fixing every other state. In the [inverse-set test](global-cut.md)
assign a vector to every subset of size 2 through n-1. Let F be
the space of linear functionals evaluated on these vectors and A
the functions affine in the membership bits separately at each size.
The rank is dim F. We count independent nonlinear directions globally,
allowing arbitrary sharing between sizes.

**Theorem.** Over every field, among successful tests of rank at
most n(n-2), the minimum of dim F - dim(F intersect A) is exactly

    B = floor(n^2/4) - n + 1.

In particular the [separate construction](nonlinear.md) is optimal
even with sharing. We prove a stability statement about the scheduling
problem as well. This resolves the question in [Shared features](shared.md)
at the tight rank. It concerns a certificate for a known extremal
automaton, and does not prove the general Cerny conjecture.

## Schedule and accounting

Initially only the full mask is certified. A remaining mask is ready
if an inverse letter sends it to an already certified mask. A paid
round takes all ready masks. A free round takes those separable from
the remaining nonready masks of the same size by an affine function.
Readiness uses the start of the round. Success means certifying a
letter fibre. The [scheduling lemma](shared.md) converts any successful
vector test to such a schedule with at most dim F rounds and at most
dim F - dim(F intersect A) paid rounds. This direction needs no
assumption on field size.

Number bits starting at state n-1, then 0 through n-2. Inverse g
shifts left cyclically and inverse f copies bit 1 to bit 0.
By the forced visits in the same lemma, at the tight deadline the
phases have sizes n-1 down to 2. Each has n positions certifying
the intervals of that size at starts 1 through n, with n denoting
0. Put

    m_k = min(k,n-k),   a_k = m_k-1,   B = sum a_k.

Let E_k be the length of the initial consecutive paid run in phase
k, capped at a_k. Write D_k = a_k-E_k and let L_k count all paid
positions after E_k in that phase. Call a phase broken if D_k > 0.

**Stability.** Every successful schedule within the deadline pays
at least B plus the number of broken phases. In particular the only
optimal payment pattern pays precisely the first a_k positions of
each phase.

Here is the accounting rule we will prove for each broken k.

    L_(k+1) >= D_k + 1
    or
    L_(k+1) + L_(k+2) >= D_k + D_(k+1) + 2.

The second alternative is used only when k+2 <= n-1. Scan k in
increasing order, opposite to execution. For an unbroken k take a
singleton block with zero demand. For a broken k take a singleton
in the first case and the block k,k+1 in the second. Advance past
the whole block. Each block charges only L indices obtained by
adding one to its own indices, so no payment is counted twice.
The last unbroken singleton needs no payment. Summing and adding
the E_k proves stability. The separate construction has at most
B nonlinear directions and rank at most n(n-2), proving equality.

## A witness with its hole at the last bit

Fix a broken k. Write h=n-k, m=min(k,h), M=max(k,h),
T=(h-1)n+1 and t=E_k+1. The first free position is t<m,
at absolute round T+t-1. Thus D_k=m-t. Let I_i be the interval
of k ones starting at i. A separator for I_t vanishes on all
later intervals since their earliest readiness is later. Comparing
consecutive intervals gives its coefficients the relations

    c_t != c_(t+k),    c_i = c_((i+k) mod n) for t < i < n.

As in [the tail exchange](tailcost.md), put u=m floor((n-1-t)/m).
Then c_(t+u) and c_(t+M) differ. For m=k step forward by k from
t+k to t+u and use c_(t+h)=c_t. For m=h step backward by h from
t+u to t. In particular m cannot divide n, so M>m.

Compare **both** coefficients to c_(n-1). Choose s among t+u and
t+M with c_s different from c_(n-1). Set

    r = n-1-s,   d = s-t.

Since u >= M-t and u >= m, we have s >= M, d >= m and
1 <= r <= m-1. Write J_k(i,r) for the interval of k+1 ones
starting at i with site i+r removed. The difference between
J_k(s,r) and I_(s+1) exchanges s and n-1. Thus J_k(s,r) must
be ready or certified by the free position. Fixing the hole at
the last site gives the useful identity d+r+1=n-t.

## Two consecutive time windows

We recall the [clock and affine obstruction](windows2.md).
A run of q zeros ending at bit p needs at least p+(q-1)(n-1)
shifts to fill, plus at least one copy per initially zero bit
in the whole mask. Before the phase of any size, certifications
at that size must be paid. Indeed the intervals and all masks
J of that size starting at zero are nonready by the clock and
span the affine slice. For size n-1 the phase starts at round 1.

Trace the witness from J_k(s,r) to the full mask. Round labels
strictly decrease, allowing the first label to represent readiness.
As in [Adjacent phase costs](windows2.md), the path goes through
J_k(i,r) down to i=1, then copies to

    Y = J_(k+1)(0,r+1).

Indeed for i>=2 the copy fixes the mask except at h, where it
creates h consecutive zeros ending at h-1 plus the hole, too late
by the clock. Shifting at 1 would require T+s rounds via J_k(0,r).
The hole never wraps on this part. Remove self-loops throughout.

Y is certified in phase k+1 at some position j. It cannot precede
that phase by the clock (for h=2 it has a single zero). It precedes
phase k because at most t of the s small-mask labels can be in
phase k and s>t. At least d of them are therefore paid in phase
k+1 strictly after j. Write e=E_(k+1).

* If j>e, then L_(k+1) >= d >= m >= D_k+1.
* If j<=e, then L_(k+1) >= d+j-e, discounting at most e-j
  payments. Here e>=1 implies h>=3, so phase k+2 exists.

In the second case continue the same path from Y. For the first
r shifts the copy is a self-loop, since the hole starts at r+1
and bits 0 and 1 stay one before each of those shifts. Count Y
and its first r shifted masks. At shift l, 0 <= l <= r, the
original run of h-2 zeros ends at n-1-l. With h-1 zeros in total
the clock gives earliest round

    (n-1-l) + (h-3)(n-1) + h-1 = T-n-l.

Thus these r+1 labels use only the last r positions of phase k+2
and the first j of phase k+1. At least r+1-j fall in the former
window. Each such certification is at size k+1 before its phase,
hence paid. None is in the initial E_(k+2) positions since
r <= m-1 and E_(k+2) < n/2. Consequently

    L_(k+1) + L_(k+2) >= d+j-e + r+1-j = n-t-e
                       = D_k + D_(k+1) + M-a_(k+1).

Finally M-a_(k+1) >= 2. If M>=m+2 use a_(k+1)<=m.
If M=m+1 then m_(k+1)<=m. This proves the second alternative.

## Reproduction

Run [check-exactshare.py](check-exactshare.py) with Python 3.10+.
For n=3 through 13 it constructs the inverse graph, computes exact
distances, checks the coefficient identifications and forced shifts,
and tests the payment inequalities over possible j and e. A path
recurrence separately verifies a necessary combined payment bound
with other sizes available at their earliest distances. The columns
are n, witness cases checked and B. The earlier [schedule search](check-shared.py)
and [construction checker](check-nonlinear.py) give independent
finite comparisons. These computations are not a formalization.
[Free closure](saturation.md) later removes the rank restriction.
