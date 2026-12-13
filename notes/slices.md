# Measuring cross-size sharing separately from nonlinearity

The [six-state cost curve](saturation.md) gives a minimum of 11
nonlinear directions at rank 24. Here we determine how much sharing
is necessary to attain that value. We also rule out a uniform cap
of n on each size's rank, even with sharing and no total rank cap.

## Three budgets for a general complete automaton

In the [inverse-set test](global-cut.md), let F be the space of
coordinate functions on the tracked masks of sizes 2 through n-1.
Let A be the functions affine in the bits separately at each size.
Let H be the sum, over sizes k, of the subspaces of F supported
only on size k. Count

    R = dim F,    b = R - dim(F intersect A),    c = R - dim H.

Thus c is the minimum number of basis elements that cannot be
confined to individual sizes, by basis extension. This definition
does not depend on how coordinates are presented.

Start with Q certified. A remaining mask is ready if some inverse
letter leads to a certified mask. A local round works on one chosen
size, a global round on all sizes. Independently, a paid round
takes all ready masks in scope, and an affine round takes those
separable from the nonready masks by affine functions of the bits
on the same size. The goal is a certified letter fibre.

**Scheduling theorem.** Over an infinite field, feasibility under
simultaneous upper bounds on R,b,c is equivalent to feasibility
under the same bounds on rounds, paid rounds and global rounds.
The direction from vectors to rounds holds over every field.

To prove it, consider one productive vector iteration. Let U be
the masks still remaining at its start and N the new masks.
Let F_i be the functions in F vanishing on every mask remaining
after iteration i. Then F_0=0. Restrict F_i to U, obtaining W
with kernel F_(i-1). The functions in W vanish off N within U,
and detect every member of N collectively. Indeed each newly
certified vector has a separator vanishing on the nonready span,
which contains all surviving vectors.

In W let X and Y be the images of F_i intersect A and F_i
intersect H respectively. Y splits by sizes, because projection
onto any one size preserves both H and the required vanishing.
The intersection X intersect Y need not be assumed to split.
Project its vectors onto individual sizes and span the results
in Y, obtaining Z. Then

    dim Z >= dim(X intersect Y).

Each size component of Z has an affine extension on that size
by projecting affine lifts. Choose a size-supported basis of Z
and extend it by size-supported vectors to a basis of Y. Use a
local affine round per first basis vector and a local paid round
per added vector. Next take a complement of X intersect Y in X,
using global affine rounds for its basis. Complete to W with
global paid rounds. The resulting vectors form a basis of W.
Their supports within U are contained in N. Thus these rounds
cover N, even if earlier extra certifications have occurred,
since readiness is monotone and vanishing constraints only weaken.

This uses dim W rounds and dim W - dim Y global rounds. At least
dim Z + dim X - dim(X intersect Y) >= dim X are affine. The
dimensions of W,X,Y telescope over iterations as increments of
F_i, F_i intersect A and F_i intersect H. The sums of the two
codimensions are bounded by b and c, respectively, even when the
algorithm stops before exhausting F.

Conversely use one coordinate per round. For payments take the
indicator of the newly taken family. For affine rounds choose
a separator nonzero on all newly taken masks at once, zero on
nonready masks and zero outside the scope. This is possible by
finite hyperplane avoidance over an infinite field. These
coordinates simulate the schedule by the [shared scheduling
argument](shared.md). Local ones belong to H and affine ones
to A. Hence the three budgets hold simultaneously.

## A separate obstruction from the inverse path

Write r_k for the rank restricted to masks of size k. For arbitrary
nonnegative integer caps on the r_k alone, over any field, success
is possible exactly when some inverse path from a letter fibre to
Q visits each tracked size at most its cap, counting the fibre.
The path stays in tracked masks until Q.

Indeed trace witnesses of earlier certifications. In certification
order each path vector lies outside the span of all later path
vectors, so each size contributes at least its visit count to
r_k. Conversely take a simple path by deleting loops and use a
separate indicator for each visited tracked mask. This realizes
the caps and uses total rank equal to the number of such visits.
The sum of caps bounds the path length even if sharing is allowed.

## Exact example over every field

Use the [same six-state automaton](tight-prices.md) with image lists

    a=(1,3,4,0,5,2),    b=(2,2,1,3,4,5).

The only tracked letter fibre is {0,1}. Inverse breadth-first
distances give 24 steps from it to Q, with two shortest mask
paths. In certification order their sizes and counts are

| Sizes | r_2,r_3,r_4,r_5 required at least |
|---|---|
| 555445544433333322222222 | 8,6,5,5 |
| 555445544433344333222222 | 6,6,7,5 |

A cap of six at each size permits at most 24 visits, so these
paths exhaust the possibilities. Both violate the cap. Seven
suffices by the second path. In particular any approach assigning
at most n coordinates per size fails universally, even allowing
arbitrary functions and fields. In fact no fixed allocation of
slice caps summing to 24 works on all six-state inputs. The
[classical family](shared.md) forces six visits at each size
within 24 steps, leaving only the uniform allocation.

**Finite theorem.** At total rank at most 24 the minimum b with
sharing allowance c at most 0, 1 or 2 is respectively 13, 13
and 11. Further sharing cannot improve 11. Thus one global
direction alone gives no saving, while two suffice to save two
nonlinear directions.

### Finite proof and reproduction

Run [check-slices.py](check-slices.py) with Python 3.10+ and
assertions enabled. At 24 rounds there is no slack. Any successful
schedule must certify some shortest path in order, one required
mask per round, by tracing witnesses from the fibre. Thus a local
round has only one possible size. For each path the checker starts
from Q alone. It tries the four round types, discards transitions
missing the required mask and retains the smallest paid count for
each certified family and exact global count.

For field-independent lower bounds it relaxes affine rounds as in
[Free closure](saturation.md). Within each active size close the
nonready family under x+y-z whenever the integer result is binary.
All these augmented membership rows are in the nonready span in
every field. Allow every remaining mask outside this closure. The
relaxation is monotone, so it preserves the required path. For
global allowances 0,1,2 and above the lower bounds are 16,16,13
on the first path and 13,13,11 on the second.

For matching upper bounds the checker replays schedules reaching
both paths. On the second path the two relevant schedules are

    AAAPPAAPPPPPPAAPPAPPPAAA
    AAAPPAApPPpPPAAAAAPPPAAA

Uppercase letters are local, lowercase global, A affine and P paid.
The global payments occur in rounds 8 and 11. Encoding
a mask by the sum of 2^i over its states, the first takes
31,46,53,58 across sizes 5 and 4. The second takes 22,39,52
across sizes 3 and 4. For every affine
step the checker verifies a single integer separator per active
size with coefficients in {-1,0,1}, vanishing on nonready masks
and taking values 1 or -1 on all newly taken masks. Thus the
coordinate construction works in every characteristic. This
finite computation uses no proof assistant.

The example rules out a fixed rank allocation per size. It still
admits the total square budget. The scheduling theorem gives no
universal construction within that budget.
