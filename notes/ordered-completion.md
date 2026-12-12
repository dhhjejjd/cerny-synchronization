# Completing the forced pairs without an anchor

Let Q have n ≥ 3 states. For every unordered pair xy prescribe a
proper set D_xy containing both endpoints and take one orientation of

    R_xy = (e_x − e_y) 1_(Q minus D_xy)^t.

A default pair has D_xy={x,y}. We work over the rationals unless
otherwise specified. The [previous repair](route-obstruction.md)
required a state outside every nonincident prescribed set. We remove
that requirement for the pairs forced by one-dimensional cut spaces.

## What shortestness gives automatically

At cut i of a shortest reset word let S_i be the prefix image, T_i
the remaining suffix map and B_i its fibre containing S_i. The
[cut space](shortest-cuts.md) has dimension

    (|S_i|−1)(|im T_i|−1).

At an internal cut this is one precisely when both cardinalities
are two. Call these cuts forced. Their matrix is determined up to a
scalar. Use the pair S_i with D=B_i and give all remaining pairs
their default sets.

**Theorem.** This entire list of n(n−1)/2 matrices is independent.
It can be extended to a basis of the n(n−2)-dimensional zero-diagonal,
column-sum-zero space by adjoining elementary matrices
(e_x−e_y) δ_z with z distinct from x,y.

Two observations explain the order and graph restrictions in the proof.

* For forced cuts i < j, T_j separates the two points of S_i. Otherwise
  the intervening letters could be deleted. Thus the pairs are distinct.
  Process them in time order, then all remaining pairs. At each vertex
  x, the set D_xy never contains an earlier neighbor of x in this order.
  Reversing it gives the local order of the previous repair.
* The forced graph is a forest with at most one additional edge, and
  the possible cycle is odd. Indeed the colouring by the two fibres at
  a forced cut properly colours all earlier edges and gives the new
  endpoints equal colours. Closing a path would create an odd cycle,
  impossible before the last forced cut. This is the
  [two-colouring argument](pivot-orders.md).

These observations need only the impossibility of interval deletion.

## A scalar test for the whole list

More generally allow separate incident-edge orders at each vertex,
always excluding earlier neighbors from the current set. In a relation
let a_xy = −a_yx be the signed edge coefficients and c_x their sum
at x. Evaluating the row at z different from x gives

    sum_(y with z in D_xy) a_xy = c_x.

For each x compute weights in its incident order by

    w_xy = 1 − sum_(u earlier than y, y in D_xu) w_xu.

All later terms vanish at y. Hence a_xy = c_x w_xy. Conversely
the complete relation space is isomorphic to the following system
on just n scalars.

    (sum_y w_xy − 1)c_x = 0                      for each x,
    w_xy c_x + w_yx c_y = 0                     for each pair xy.

Indeed the first equation restores the definition of c_x, the second
ensures consistent edge coefficients, and the recursion is exactly the
remaining row equations. The correspondence is injective since c_x
is recovered by summation. This reduction works over any field.

## Why the forced pairs always pass

Consider a relation. Call a state active if c_x is nonzero. All edges
with nonzero coefficients have both ends active. At each active state
there must be at least two nonzero forced edges.

If all incident forced coefficients vanish, the equation at each
z different from x requires a default edge xz with coefficient c_x,
since no other default contributes there. Thus every incident edge
is a default. Summing gives c_x=(n−1)c_x, impossible. If the
only nonzero forced edge is xy, its coefficient equals c_x since it
is first among nonzero entries and defaults come last. Each default
to a point outside D_xy then has coefficient c_x and each other default
has coefficient zero. This count requires care if some other forced
edge xz has zero coefficient. The row equation at z then forces z to
belong to D_xy, since defaults to other points cannot contribute at z.
Thus every point outside D_xy really does give a nonzero default.
The coefficient sum would be (1+|Q minus D_xy|)c_x, also impossible.

Consequently the graph of nonzero forced edges, if nonempty, has
minimum degree two. By the forest-plus-one-edge property it is exactly
one odd cycle. At each vertex on it the first nonzero forced coefficient
is c_x and the second is either zero or c_x by the recursion. Both
are nonzero, so both equal c_x. Across every cycle edge one has
c_y=−c_x. Odd length contradicts activity over the rationals.
This proves independence. The elementary matrices span by taking
differences in each column, proving the extension assertion.

The same proof applies if each component of the prescribed graph
has at most one cycle and any such cycle is odd, provided defaults
come last and the local exclusion rule holds. Forced edges with
D_xy={x,y} may still be counted as prescribed in this argument.

## Local order alone does not suffice

Here is an abstract seven-state example, **not** a shortest-word
counterexample. On vertices 0 through 5 use a six-cycle with indices
modulo six. For its edge i to i+1 take

    D_i = {i,i+1,i+3,i+4}, with vertex 6 added exactly when i is even.

All other pairs are defaults. All sets are distinct. Put the cycle
edges first in any order. Neither incident cycle set contains the other
cycle neighbor, so the local exclusion rule holds.

Give oriented edge i to i+1 coefficient (−1)^i. Give i to i+3
coefficient −(−1)^i for i=0,1,2 and set the rest to zero. In row i
the two incident cycle coefficients are both (−1)^i. The two cycle
sets have union Q and intersection {i,i+3}. Their complement
indicators therefore sum to the complement indicator of that pair,
which cancels the opposite-edge contribution. Row 6 vanishes.
The witness and a modular rank of 20 show rational nullity exactly
one. Opposite cycle edges are each contained in the other's set, so
they could not satisfy full chronological separation.

## Stronger question for tight cuts

At every [tight cut](tight-pairs.md) choose a pair needing exactly
the remaining length to merge and put D=B_i. Again use defaults
elsewhere. A later suffix separates every earlier chosen pair by
length, giving the local orders automatically. This includes the
forced cuts, since the prefix image there is a pair and any shorter
merger would shorten the word. The forced-graph argument does not
extend directly, since suffixes can now have more than two fibres.

Is this full list independent for a suitable choice of tight witnesses
on every shortest word? The [separated-pair theorem](separated-pairs.md)
allows the functional to vary and does not require the additional
defaults. Even a positive answer here would leave the problem of
matching the non-tight cuts to independent representatives.

## Checks and scope

Run [the Python checker](check-ordered-completion.py) with
`python notes/check-ordered-completion.py` beside the earlier helpers.
It checks local exclusion, the forced and tight completion systems,
and the seven-state example. The modular checks use 1,000,003.
Full column rank modulo this prime certifies rational independence.
The program also directly checks the full matrices through n=4.

| n | shortest words | forced cuts | tight cuts |
|---|---:|---:|---:|
| 3 | 354 | 324 | 324 |
| 4 | 36900 | 27120 | 65856 |
| 6 | 2766 | 175 | 14086 |
| 7 | 3090 | 50 | 17533 |
| 8 | 3430 | 21 | 20814 |
| 9 | 3574 | 15 | 22523 |
| 10 | 3664 | 3 | 24114 |

The first two rows exhaust unordered pairs of distinct transformations
on labelled states and all shortest words. The other rows use the
[earlier sampling protocol](tight-pairs.md) with seed 732, 3,000
inputs per size and up to two shortest words each. Both completions
passed for every tested word using the first maximizing pair at each
tight cut. General arguments are paper proofs without proof-assistant
formalization. No priority claim is made. This gives no new general
reset threshold bound.
