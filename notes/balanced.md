# Balanced returns on equal prime cycles without fibre divisibility

Let a be a letter with s >= 2 cycles, all of the same prime length
p, and let H be its maximum transient height. Write C for the
periodic points, m=sp, and pi for the action of a on C. For a
nonempty list of letters b use the return maps f induced on C by
b a^H. They cost L=H+1. Suppose pi and the returns synchronize C.

For each f let d_f be the s-vector whose j-th entry is the number
of inputs in C sent into cycle j, minus p. Assume positive weights
lambda_f exist with sum lambda_f d_f = 0.

**Theorem.** The reset threshold is at most (m+H-1)^2 and hence
at most (n-1)^2 in any of these cases.

1. H=0, with any number of cycles.
2. s=2, with any transient height.
3. The vectors d_f span the full zero-sum space on the s cycles,
   with any transient height.

No divisibility of the fibre sizes is required. In particular with
two cycles a single synchronizing return system with equal traffic
in the two directions suffices. Two returns with opposite signs of
the net traffic also satisfy balance if used as the list and they
synchronize C together with pi. For H>0 synchronization on C under
the indicated maps is a separate hypothesis. The result sharpens
the uniform-law criteria in [Changing measures](mixture.md).
The averaging and growth ingredients are from [Return levels](returnlevels.md).
We give the details of how to charge the rotations and the returns
separately.

## Detection and costs

Use rational columns on C. Let T push forward by pi and let
h_f=f_*1-1 be the indegrees minus one. Let V be the span of
T^j h_f for all returns and 0<=j<p. These columns have a strictly
positive dependence by cycle balance, summing the rotations with
equal weights for each f. Thus any target whose indicator detects
V (has nonzero pairing with it) expands within H+p letters. Indeed
one pairing is positive, giving a gain under inverse image by
f pi^j. If all h_f are constant within cycles, this costs only L.

More generally suppose every vector of a space is spanned by
u_* h for h in V and words u in pi and the returns costing at
most c. Detection gives an expansion within H+p+c, or L+c in
the constant case. Choose a least cost detecting u among all
such words, including the empty word. Its pullback preserves
size. Indeed the imbalance of u is the sum of the generator
imbalances pushed through proper suffixes, by the identity
h_(fg)=g_*h_f+h_g. All these terms pair to zero by minimality.
The pullback detects V, so prepend the positive block. If the
space generated from V becomes invariant under all generators,
it detects every proper nonempty target since a reset imbalance
is in the space and changes every such size.

A return must have a collision. Start with one inverse collision
at cost L, use the expansion bounds at sizes 2 through m-1,
then prepend a^H. Each size pays at most once, so the fixed
charge outside those expansions is 2H+1.

## Two ways to grow the space

The zero-sum space on C splits into E, the cycle-constant
zero-sum columns, and U, the columns of sum zero on each cycle.
Rotation averaging projects onto E. On U each cycle gives a
simple rational module of dimension p-1 by irreducibility of
1+z+...+z^(p-1). Every rotation-invariant subspace splits under
these projections and its U part has dimension divisible by p-1.
These facts also hold for p=2. The E projection of V is the
span of the d_f lifted to constant values on cycles, up to scale.

For H=0 use ordinary dimension growth. Starting with V, adjoin
all one-generator images at each step. There are at most
m-1-dim V strict steps before stabilization, each costing one
letter. If V has a nonconstant component, dim V >= p-1, so
every expansion costs at most p+m-1-(p-1)=m. Otherwise use
initial cost one and dim V>=1. Thus the total is at most
1+(m-2)m=(m-1)^2.

For general H use rotation-invariant stages instead. From W
adjoin all rotations of f_* W for all returns to get W'. A
strict stage costs at most L+p-1=H+p on top of the cost of W.
If the increment lies entirely in U modulo W, only p-1 shifts
starting at zero are needed, costing H+p-1. In fact the sum
of all p rotated copies of each new vector belongs to W because
its E projection already lies there. If the increment is entirely
in E modulo W, no shift is needed and the cost is L. Each of
these cost statements follows by appending the return and then
the indicated rotations to the generating words. A stationary
stage is invariant under all generators.

## All cycle contrasts available

If E is contained in V, a target missed by V must have equal
counts on the cycles. Thus only p-1 sizes, the proper positive
multiples of s, can require extra work. Each strict stage adds
at least p-1 dimensions in U, so there are at most s such stages.
The total is at most

    2H+1 + (sp-2)(H+p) + (p-1)s(H+p-1).

Subtracting from the proposed square leaves

    H^2 + (s-2)H + s(s-2)p^2 + 2p-s >= 0.

For s=2 this applies whenever any d_f is nonzero.

## Two cycles with zero net traffic for each return

Now let s=2 and V contained in U. It is nonzero by the collision.
Put B=H+p. We can afford cost 2B at every size, since

    (2p+H-1)^2 - (2H+1) - (2p-2)2B = H^2.

If V=U, one further stage suffices. Otherwise dim V=p-1.
Consider the first enlarged space W'. Stabilization or reaching
the full space already suffices within 2B. There are only two
other possibilities.

* If W'=U, reaching it costs at most B-1 extra. Its only
  undetected proper nonempty targets are whole single cycles.
  They have the same size p, so only one size can cost another
  L for the final constant direction. The remaining slack is
  H^2-H+2p-3, nonnegative for integer H.
* If W'=V+E, the first extra cost is L. Now only the p-1
  even sizes can need a further B-1 to add the remaining
  nonconstant component. The bound is

      2H+1 + (2p-2)(B+L) + (p-1)(B-1).

  The slack is H^2-(p-1)H+(p-1)^2, which is positive.

This exhausts the cases. The distinction between a single size
and all even sizes is what allows arbitrary H.

## Finite checks and scope

Run [check-balanced.py](check-balanced.py) with Python 3.10+
and assertions enabled. It computes shortest expansions directly
by reverse Dijkstra search over subsets with edge costs 1 and
H+1, independently of the module calculation. It checks all
96 maps on two 2-cycles having balanced totals, of which 40
synchronize with rotation, at H=0,1,3. It also checks 210
synchronizing samples from 230 trials with one or more returns,
including three and four cycles. The tests verify the sum of
worst expansion costs and a reset bound. No formalization is
claimed. With positive height and more than two cycles, balance
alone without the span hypothesis is not settled here. General
unbalanced returns and the unrestricted conjecture remain open.
