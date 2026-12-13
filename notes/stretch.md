# An unavoidable pair cost greater than n in infinitely many degrees

For each odd m >= 3 there is a strongly connected synchronizing
binary automaton on n=3m states with just one nonsingleton letter
fibre F. The shortest word whose inverse image of F has more than
two elements has length exactly n+2. In particular **every**
successful [inverse-set certificate](slices.md), over any field
and at any total rank, has rank at least n+2 on the pairs alone.

The six-state obstruction allowed two different overloaded sizes
on its shortest paths. Here the overloaded size is fixed and the
obstruction survives unlimited time. This concerns the fibre from
which a reset must grow. A hard arbitrary extension target need not
have that property.

## Two cycles and a modified letter

Use states X_i modulo m and Y_j modulo 2m. The letter a subtracts
one on both cycles. The letter b agrees with a except for

    X_0, Y_0 -> Y_1
    X_2      -> Y_(m-1)
    Y_2      -> X_(m-1)
    Y_m      -> Y_(2m-1).

The cycles and the two crossing directions give strong connectivity.
Write A,B for inverse images under a,b respectively, applying
operations in the order listed. A increments indices. B acts by
the same increment on singletons except at

    X_1      -> empty
    Y_1      -> {X_0,Y_0} = F
    X_(m-1)  -> Y_2
    Y_(m-1)  -> X_2
    Y_(2m-1) -> Y_m.

On sets take unions. Thus a pair grows exactly when B is applied
with Y_1 present and X_1 absent.

## The first growth

There is a path from F to a triple in n+2 operations,

    A^(2m-1), B, A^(m+1), B.

The first B gives {Y_2,Y_m}, and the second sees Y_1 but no X_1.

A shortest path to first growth stays on pairs until it grows.
After a singleton loss it would have to re-enter at F, wasting
the initial segment. Before leaving the pairs

    C_i = {X_(i mod m), Y_i},     0 <= i < 2m,

no growth is possible. A advances by one cyclically. B also
advances except at the following indices.

* At 1 it returns to F and at m+1 it loses a state.
* At m-1 it returns to C_2.
* At 2m-1 it leaves for {Y_2,Y_m}.

Since m>=3 none of these transitions skips forward toward the
exit. Leaving takes at least 2m operations. From {Y_2,Y_m}
the first appearance of Y_1 requires at least m+1 more operations.
Indeed before Y_1 appears the only new entry from X to Y is at
Y_2. On Y, indices advance by one, leave the cycle, or return
from 2m-1 to m under B. Reaching 1 therefore requires passing
through 2m-1 and 0, starting no higher than m. One further B is
necessary for growth. This proves the exact length.

## Why all pairs merge

Call a pair good if some word merges its two states. Goodness
is invariant under simultaneous rotation. If a pair is good,
choosing one preimage of each endpoint under the same letter
also gives a good pair. This last operation differs from taking
the entire inverse image when a fibre has size two.

F is good, hence so is C_(2m-1). Pulling it back by b shows
that {Y_2,Y_m} is good. Classify Y pairs by their shorter
cyclic distance d, from 1 to m. An entire distance class is
good as soon as one representative is good.

1. For 1 <= d < m, goodness at d gives goodness at m-d.
   Use Y_(2m-1) and Y_(2m-1-d). Their b preimages are Y_m
   and Y_(2m-d). Starting at m-2 this gives distance 2.
2. For even d from 2 through m-3 use Y_1 and Y_(1+d).
   The latter has ordinary preimage Y_(2+d), since m-1 is
   even and 1+d is odd. Choosing Y_0 for the first endpoint
   gives distance d+2. This covers all even distances up to
   m-1. Step 1 gives all odd distances below m.
3. Use distance 2 with Y_1 and Y_(2m-1). Choosing Y_0 and
   Y_m gives the missing distance m.

For a mixed pair rotate its X point to X_2. There are two
possible Y positions differing by m, so choose one other than
Y_2. Applying b sends both points into Y. For a pair within X
rotate one point to X_2 and apply b. One image is in Y, so this
also reduces to a known case, allowing collisions. Thus all
pairs merge. Repeatedly merging two points of the current image
strictly reduces its size and proves synchronization.

## Budget consequence and limits

Trace witnesses from the certified fibre toward the full set.
Every step uses a strictly earlier certificate. The first growth
requires at least n+2 pair visits, including the initial fibre
and excluding the triple. These pair vectors are independent by
separation from later survivors in certification order, as in
[the path bound](slices.md). The conclusion also applies to the
last singleton departure when tracing a reset backwards.

A reset within the square would have at most n(n-2) tracked
visits after leaving the singleton. It must therefore spend at
most n(n-3)-2 on sizes 3 through n-1 together. This is a necessary
compensation, not an upper bound on the length of a reset. The
first growth path alone need not extend optimally to the full
set. [A repeated word](sweep.md) proves the square for this family.

Run [check-stretch.py](check-stretch.py) with Python 3.10+ and
assertions enabled. It constructs the forward letters, checks
strong connectivity, computes all merging pairs and independently
searches the inverse pairs for odd m from 3 through 101. Forward
image search gives reset thresholds 37 and 77 for n=9 and 15,
respectively. These last two values are finite results. The
general argument has not been formalized.
