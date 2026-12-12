# Projected triangles and the limits of opposite orders

Consider distinct pairs e_i in time order, with partitions given by
maps T_i. Each partition has at least two blocks, identifies its own
pair and separates every earlier pair. These are the hypotheses
available for one witnessing pair at each tight cut of a shortest
reset word. Write B_i for the indicators of the blocks off the pair.

In the [ordered row test](opposite-orders.md), assign a pair to its
later endpoint in a state order. At each vertex we need independent
choices from the assigned B_i, one per pair. We work over GF(2).
Successful choices lift to actual independent pair matrices over
the rationals by the earlier triangular argument and an odd minor.

## A sufficient condition with any number of blocks

At index j and endpoint x of e_j form the set

    N = {T_j(y) : xy is an earlier pair}.

Call it a projected triangle at x if some earlier pair uv has both
T_j(u) and T_j(v) in N. Indeed their images are distinct, and both
are joined to T_j(x) by images of earlier pairs. Only triangles
using two earlier edges incident to this particular x are tested.

**Theorem.** In the absence of projected triangles, at most one
vertex fails to admit independent choices on its entire incident
list. For every order, it or its reverse works for all the pairs.

**Proof.** At a fixed vertex x it suffices to choose independent
functions in the respective spans of B_i. Multilinearity of a
nonzero minor then gives choices of individual indicators. We will
use functions zero on the block of x and one on all earlier neighbors
of x. The full exterior sum always works for these value requirements.

For any such functions a local dependence has nonzero coefficient
sum. Otherwise evaluation at the first opposite endpoint forces the
first coefficient to vanish, and induction gives the rest. In fact
the first coefficient equals the sum. With sum normalized to one,
all coefficients are determined in order by evaluation at successive
opposite endpoints. This uses only the earlier-neighbor values.

Let ab be the first pair. At x outside this pair we can also make
each chosen function separate a,b. Their blocks are distinct and
cannot both occur among the required one-blocks, by the triangle
hypothesis. If one is the block of x it must receive zero. Thus the
choices are possible. Evaluation at a plus evaluation at b now forces
the coefficient sum of any dependence to be zero. This proves local
independence at x.

Suppose both a and b fail. Start with full exterior sums at both.
Each side then has a normalized dependence using ab and at least
one further edge. Let az, interchanging a,b if needed, be the first
further edge used on either side. Evaluating the relation at a on
column z gives f_ab(z)=1. Indeed az contributes zero there and the
later coefficients sum to one.

At b keep all choices before az. For each incident edge after az
make its function vanish at z while still taking value one at all
earlier neighbors of b. This is possible because a is such a
neighbor and the earlier edge az would otherwise give a projected
triangle at b. If there is a dependence, its normalized coefficients
before az are unchanged by triangularity. Only ab has a nonzero
coefficient there. Evaluating at z now gives 1=0. This proves the
first assertion.

At a possible exceptional vertex the two orders assign disjoint
sublists. If both failed, the full exterior sums on each sublist
would give a dependence. Extending by zeros gives two independent
relations on the star, contradicting triangular uniqueness. This
proves the reversal assertion.

The same reasoning yields a distance test. At any vertex one may
use any reference pair uv separated by all incident suffixes, if
its images never both lie in N. For a shortest word of length L,
distance d(u,v) > L-i at the first incident cut i guarantees the
separation. Also, a projected triangle formed at j from edges with
latest index h has all three image-pair distances at least j-h.
Indeed the suffix at j consumes L-j letters on a pair originally
requiring at least L-h. Thus a word of rank at most two and length
less than j-h rules out this triangle by the pigeonhole principle.

## An exact test for the existence of an order

For arbitrary partitions, repeatedly take any vertex admitting
independent choices on its remaining incident list, put it last
among the remaining vertices, and delete its edges. This succeeds
exactly when some order works. The last vertex of any solution must
pass. Moving a passing vertex to the end only removes constraints
at other vertices, proving the converse inductively. This is the
output-row counterpart of [input pivot elimination](pivot-orders.md).

A vertex with a failing incident list has a unique minimal failing
sublist. Every failing sublist supports a dependence of the full
exterior sums, so contains the support of their unique local
relation. For uniqueness of the minimal sublist, let r(J) be the
rank of the union of all lists on J. Always r(J) >= |J|-1 by the
same triangular argument. Two distinct minimal failures A,B would
have ranks |A|-1 and |B|-1 by Rado's theorem, and their intersection
has rank at least its size. Submodularity would give rank at most
|A union B|-2, impossible. Consequently a stalled elimination gives
a set of vertices each retaining its entire minimal failure inside
the set.

## A shortest-word obstruction to reversal with fixed pairs

On states 0 through 5 take transformations in image-list notation

    a = (2,3,4,1,0,5),    b = (5,1,4,1,2,1).

The word baababb is shortest of length seven. Breadth-first search
gives three shortest words. At cut one the pair 24 needs six more
steps. Follow this same pair through the word. Every cut is tight.
The table lists the complete options for the paired test, writing
a digit for the singleton indicator at that state.

| cut | prefix image | tracked pair | exterior options |
|---|---|---|---|
| 1 | 1245 | 24 | 0 |
| 2 | 0345 | 04 | 2 |
| 3 | 0125 | 02 | 4 |
| 4 | 145 | 45 | 0,2 |
| 5 | 035 | 05 | 2,4 |
| 6 | 15 | 15 | 0,2,4 |

For the order (0,1,2,3,5,4), row 4 receives cuts 1,2,4 on just two
coordinates. In reverse, row 0 receives cuts 2,3,5 on just two
coordinates. Both fail over any field. At cut 5 the earlier neighbors
4 and 2 of 0 occupy the two exterior blocks, and the earlier edge
24 joins them. This is precisely a projected triangle.

Of 720 orders, 360 fail and 120 fail in both directions. Restoring
the full prefix images makes **every** order pass. Thus a single
coherently tracked pair per cut can lose the reversal property even
when the full cut lists retain it. This does not contradict the
[separated-pair theorem](separated-pairs.md), which imposes no
single-row constraint, or refute fixed full exterior independence.

## Finite checks

Run [the Python check](check-triangle-anchors.py) with
`python notes/check-triangle-anchors.py` from the repository root.
It checks the example above and a separate eight-state deletion-minimal
word with two disjoint three-edge stars. The latter word has length
seven and its automaton has threshold two. In each star two disjoint
indicators are followed by a choice of those two. Both orientations
fail when one center is last among its four vertices and the other
first, giving 5040 of 40320 orders.

On the [earlier sample](row-slots.md), use the lexicographically
first maximizing pair independently at each tight cut. Only these
pairs are tested. The last two columns count failures of the two
label orders together and of elimination over all possible orders.

| n | words | no projected triangle | at most one failing star | both fail | stuck |
|---|---:|---:|---:|---:|---:|
| 6 | 2766 | 1804 | 2763 | 1 | 0 |
| 7 | 3090 | 2085 | 3088 | 1 | 0 |
| 8 | 3430 | 2463 | 3430 | 0 | 0 |
| 9 | 3574 | 2686 | 3574 | 0 | 0 |
| 10 | 3664 | 2884 | 3664 | 0 | 0 |

Elimination constructs and verifies an order in every sampled case.
These are finite checks of paper arguments without proof-assistant
formalization. Whether elimination can stall on tight pairs of a
shortest word is open here. Joint matching with non-tight cuts and
the general Cerny conjecture remain unresolved.
