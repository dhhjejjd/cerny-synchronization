# Bridge constraints for chronological pair completion

Use the setting of [chronological exclusion and even cycles](chronological-pairs.md).
For each unordered pair xy of n states take a proper set D_xy containing
x,y. Order the exceptional edges (those with |D_xy| > 2) so that no
earlier pair lies inside a later set. All other pairs have D_xy={x,y}.
Take one orientation per pair and work over the rationals with

    R_xy = (e_x - e_y) 1_(Q minus D_xy)^t.

**Theorem.** The entire list is independent if the exceptional graph G
has pairwise vertex-disjoint simple cycles. The number of cycles in a
connected component is unrestricted.

Here is a more general test. Write

    b_e = (|D_e|-2)/(n-2),    d_e = denominator of b_e in lowest terms.

Repeatedly delete edges incident to leaves and bridges e satisfying
either condition below. A side means one of the two parts of the
bridge's own component after cutting it. Measure degrees in the current
graph *before* cutting the bridge.

* One side has all degrees at most three.
* One side has all degrees at most four and d_e has an odd prime factor.

If the remainder is a pseudoforest, independence follows. In particular
the second degree bound applies to every bridge with such a side for
odd n, since 0 < b_e < 1 on exceptional edges.

## The cut identity

In a relation use signed coefficients a_xy = -a_yx and c_x = sum_y a_xy.
At column z the equation in row x reads

    sum_(y with z in D_xy) a_xy = c_x.

Summing over z and subtracting twice the row sum gives

    sum_y b_xy a_xy = c_x.

Defaults disappear. Let H consist of the nonzero exceptional edges on
the active vertices (c_x nonzero). Summing again, for any vertex set U,

    sum_(x in U) c_x = sum_(x in U, y outside U) b_xy a_xy.       (1)

By the [earlier triangular argument](chronological-pairs.md), inactive
vertices have only zero coefficients, and H has minimum degree two
for a nonzero relation. At an active x, list its H edges in time order
and divide their outgoing coefficients by c_x. Each resulting number
is 1 minus a subset sum of the preceding numbers, by evaluating at
the opposite endpoint. Defaults cannot contribute there. Hence the
numbers are nonzero integers. The first two are 1, the third is 1 or
-1, and the fourth has absolute value at most 2.

Suppose uv is a bridge of H and U is its side containing u. By (1),

    b_uv = sum_(x in U) c_x / a_uv.

If all degrees on this side are at most three, c_u/a_uv is a sign.
Across every internal edge xy the ratio c_y/c_x is also a sign by
skew symmetry. Thus b_uv is an integer, impossible. With degrees at
most four these ratios are signed powers of two, allowing negative
exponents. The sum has denominator a power of two. This proves the
second obstruction. More generally every denominator prime must
divide some local normalized coefficient on this side, by multiplying
ratios along paths from u.

Initially H is contained in G. A surviving H edge that is a bridge
in the current graph would also be a bridge in H, with each side
contained in its corresponding current side. The degree bounds can
only improve. Thus no deletion removes an H edge. If the remainder
is a pseudoforest, H could only be a union of cycles, excluded by the
[chronological cycle proof](chronological-pairs.md).

For the stated theorem, suppose a component of H has several disjoint
cycles. Contract each cycle to a point. Every remaining edge was a
bridge, so the result is a tree. By minimum degree, each leaf comes
from a cycle. Its unique outgoing bridge has a side consisting of that
cycle with degrees two and three, a contradiction. This leaves only
cycle components, already excluded.

The same proof bounds nullity by the number of vertices whose removal
allows the test to succeed. Indeed impose c_x=0 on those vertices,
keeping n and all D sets unchanged. Every incident coefficient then
vanishes, and the test applies to the remaining support. Thus evaluation
on the removed vertices is injective on the relation space.

## Checks and scope

Run [the check](check-bridge-pairs.py) with
`python notes/check-bridge-pairs.py` from the repository root.
For two triangles joined by a bridge on six states, try all 5040 edge
orders, taking the least legal third point at each step. The greedy
rule completes 4032 orders. All pass the bridge test and have direct
matrix rank 15 modulo 1000003, certifying rational independence.
This does not enumerate all assignments of sets.

On the [previous shortest-word sample](chronological-pairs.md) the
columns count words certified by each sufficient test.

| n | words | pseudoforest | after pruning |
|---|---:|---:|---:|
| 6 | 2766 | 2725 | 2725 |
| 7 | 3090 | 3028 | 3029 |
| 8 | 3430 | 3367 | 3367 |
| 9 | 3574 | 3506 | 3507 |
| 10 | 3664 | 3622 | 3622 |

The gain is two words. All 16524 pass the separate modular scalar
check, including the 274 outside the new sufficient test. These are
finite checks of a paper proof with no proof-assistant formalization.

The application uses one tight witness per tight internal cut and
the full suffix fibre as in the earlier note. Bridgeless supports
with overlapping cycles remain a problem. This argument does not
assign non-tight cuts or establish the general Cerny bound.
