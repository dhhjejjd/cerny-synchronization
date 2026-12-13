# Moving the missing site to the end of the mask

For the classical Cerny family let b be the shared nonlinear cost
of any successful [inverse-set test](shared.md) of initial rank at
most n(n-2), over any field. Put

    m_k = min(k,n-k),   M_k = max(k,n-k),   a_k = m_k-1,
    B = sum_{k=2}^{n-1} a_k = floor(n^2/4)-n+1.

**Theorem.** For n >= 3,

    b >= B - (1/2) sum_{k=2}^{n-1} max(0, 3m_k-n).

In particular the minimum cost is at least (5/24)n^2 - O(n).
The [known construction](nonlinear.md) costs B. Thus sharing saves
at most a fraction 1/6 + O(1/n) of that cost. For small n one
can also take the maximum with the [earlier bound](windows2.md)
of B/2. An exact finite refinement below uses a path matching.

## A general way to count earlier payments

In the [schedule formulation](shared.md) a paid round can certify
all ready sets, and a free round uses affine separation on each
size. Any successful vector test supplies a schedule with at most
b paid rounds. Here b counts the dimension of coordinate functions
modulo functions affine on each size separately.

The following observation works for arbitrary complete automata.
At a free round suppose X must be newly certified. If the augmented
membership vector (1,X) is in the span of a same-size family of
known nonready masks together with (1,Y), then Y must be ready or
already certified. Indeed the separating affine function detects X
and vanishes on the known nonready masks. Use augmented vectors for
all masks in this statement.

Thus there must be a path from Y to the full mask by inverse
letters, with strictly decreasing positive round labels on the
nonterminal masks starting at or before the current round. The
first label may stand for readiness alone. In any strictly earlier
time interval, count the path labels at sizes where all certifications
at those times require payment. Minimizing this count over paths
and allowed timings gives a lower bound on payments in that interval.
This uses a single path, so distinct labels really do cost distinct
rounds. The same reasoning allows several exceptional masks Y if
one minimizes also over the choice of Y. In general the hard part
is finding a span relation giving a useful cost.

## The exchange

Use the notation and clock of [Adjacent phase costs](windows2.md).
In bit order starting at physical state n-1, inverse g shifts left
and inverse f copies bit 1 to bit 0. The forced schedule at size k
certifies the cyclic intervals I_i of k ones at starts 1 through n
in order, beginning at round T=(n-k-1)n+1. Let P_k be the number
of paid rounds in this phase. Write h=n-k, m=m_k and M=M_k.

Suppose position t of this phase is free, 1 <= t < m. An affine
separator detecting I_t and vanishing on the later intervals has

    c_t != c_(t+k),     c_i = c_((i+k) mod n) for t < i < n.

These follow by comparing consecutive interval values. In particular
c_(t+h)=c_t. Instead of using the first multiple of m above the
origin t, use the last one still inside the mask. Set

    u = m floor((n-1-t)/m),    s = t + min(M,u),    r = |M-u|.

The coefficients at t+u and t+M differ. Indeed, if m=k then
c_(t+u)=c_(t+k) by repeated forward steps of k and c_(t+M)=c_t.
If m=h then from t+u repeatedly subtract h, using the displayed
equalities at each index above t, to reach t. Now t+M=t+k.
Either description works in the tie case, forcing a contradiction.

Since M-t <= u <= M+m-1-t, we have

    s >= M,    s-t >= m,    s+r < n,    0 <= r < m.

If m divides n then u=M, so this free round is impossible.
Otherwise r>0. The mask J(s,r) consisting of k+1 cyclic ones
from s with site s+r removed must be ready or certified. Its
difference from I_(s+1) exchanges the two unequal coefficients.

The path argument in [the previous proof](windows2.md) applies
with this new s. To recall why, from J(i,r) for i from s down
to 2 the only useful step is a shift. The hole stays above bit 1.
At i=h the copy creates h consecutive zeros ending at h-1 plus a
hole, too late by the zero-run clock. At i=1 shifting to J(0,r)
would require T+s rounds in total. Copying leads to a size k+1
mask requiring at least T-n rounds. Thus the s mask labels all
lie strictly after T-n. At most t lie in phase k. Every size k
certification before T costs a payment, since all intervals and
all J(0,r) are then nonready and span the affine slice.

Consequently at least min(M,u) rounds strictly after the first
in phase k+1 are paid. In particular, if P_k < a_k, use the first
free position t <= P_k+1 to obtain

    P_(k+1) >= m,       P_k + P_(k+1) >= s-1 >= M-1.

## No double counting

Pair each deficient phase k (P_k < a_k) with k+1. These pairs
are disjoint since a_(k+1) <= m. All unpaired phases pay at least
their baseline a_k. The loss on a pair is at most

    L_k = a_k + a_(k+1) - (M_k-1)
        = 3m_k - n - 1 + delta,   delta = m_(k+1)-m_k.

Thus B minus the maximum matching weight on the path of sizes,
with edge weights L_k and the empty matching allowed, is a lower
bound. Edges with m_k dividing n can be deleted. For the simpler
formula in the theorem put w_k=max(0,3m_k-n). Then

    (w_k+w_(k+1))/2 >= 3m_k-n + 3 delta/2 >= L_k

since delta >= -1. Sum over disjoint pairs. In particular a positive
loss requires n/3 < k < 2n/3. Finally the function
max(0,3 min(x,1-x)-1) on [0,1] is a triangle of base 1/3 and
height 1/2. Hence the sum of the weights is n^2/12 + O(n),
giving the stated asymptotic bound.

## Verification and scope

[The Python checker](check-tailcost.py) uses full inverse-graph
distances, path minimization and coefficient identifications for
n=3 through 16. It also minimizes phase counts under the necessary
first-free-position inequalities. For n=16 the simple bound gives
38 and the count relaxation gives 41, against a construction cost
of 49. These are lower bounds, not exact schedule costs. A separate
matching recurrence checks the numerical comparison through n=1000.
No formalization is claimed. The [exact shared cost](exactshare.md) is now known.
The general reset bound remains open here.
