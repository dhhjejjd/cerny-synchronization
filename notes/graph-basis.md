# Path matrices on connected graphs

Let G be a connected undirected simple graph on Q with n ≥ 3 vertices.
It is an auxiliary graph on the states. It need not be the transition
graph. For each unordered pair choose one simple path with vertex set
P(x,y). Use either orientation for the matrix

    R(x,y) = (e_x − e_y) 1_(Q minus P(x,y))^t.

Write E(x,y,z) = (e_x − e_y) δ_z for three distinct vertices.
All matrices have zero diagonal and zero column sums. We use the
[faithful lift](forest-cuts.md) of dimension n(n−2). This note gives
two different choices of paths. The first permits arbitrary ties
between shortest paths. The second gives a determinant formula but
may retain paths that are no longer shortest in the final graph.

## Arbitrary shortest paths

**Theorem.** If G is not a path graph, every choice of one shortest
path per pair gives independent R over the rationals. No consistency
between tie choices is required. The list can be completed by E matrices.

Write a_xy = −a_yx for the signed coefficients of a relation and
c_x = sum_(y ≠ x) a_xy. In row x the equation at column z ≠ x is

    sum_(y : z in P(x,y), y ≠ x) a_xy = c_x.                (1)

For fixed x the coefficient matrix on the left is unit triangular
when vertices are ordered by increasing distance from x. Only y itself
can be on the chosen path at distance dist(x,y). In particular c_x=0
forces the whole row of coefficients to vanish.

Sum (1) over neighbors z of x. Every chosen shortest path from x
contains exactly one neighbor of x, since a later neighbor would
give a shortcut. Hence c_x = deg(x)c_x. Only leaves can have nonzero
rows. If z is a leaf distinct from x, it cannot be an internal vertex
of a simple path, so (1) gives a_xz=c_x.

With at least three leaves, skew symmetry gives c_x=−c_z between each
pair of leaves, forcing zero over the rationals. With fewer than two
leaves there is no possible nonzero edge. With exactly two leaves a
relation could only use their one pair. Its shortest path cannot
contain every vertex unless G is a path graph, since any chord
would shorten the path between the two leaves. Thus this
matrix is nonzero as well. The excluded path graph has a zero matrix
for its two endpoints.

Finally all E together span by taking differences in each column,
so greedy basis extension suffices. This proves the theorem.
It also works in odd characteristic provided deg(x)−1 is nonzero
in the field for every nonleaf.

## Explicit completion from a cycle

Take a connected graph with a cycle. Begin with a shortest cycle
(which has no chord) and add the remaining vertices one by one in
any order keeping the induced graph connected. Let k_x count the
neighbors of x already present when x is added.

**Theorem.** One can select paths, using the one-edge path for every
edge of G, and add exactly n(n−3)/2 matrices E so that the absolute
lattice determinant is

    product over added x with k_x ≥ 2 of (k_x−1).           (2)

In particular an order using at most two earlier neighbors at every
step gives an integral basis, including for a cycle with arbitrary
trees attached. For acyclic branching graphs the separate
[tree construction](tree-basis.md) has determinant of absolute value
two.

Start with the [arc basis](arc-basis.md) on the cycle of size r.
Use every shorter arc for its pair. For even r use the half-cycle
starting in the second half of the numbering for each antipodal pair.
Keep the complementary E entries from that construction. The starting
absolute determinant is one.

At every step retain earlier paths and E entries. An old R therefore
acquires a new column equal to its output difference. To track the
determinant, use three sets of integral coordinates as in the tree
construction. They consist of the new row on old columns, the old
lattice and the new column with sum zero. Indeed the new row can first be cleared
using elementary differences in each old column. This leaves exactly
the other two sets of coordinates.

### At least two earlier neighbors

Let U be the m old vertices and x the new one. For x to each y in U
choose any shortest path in the current graph. Pick p among its old
neighbors and add E(p,y,x) for every y in U except p. These m−1
extras give an integral basis for the new column.

In the new row, the m new path matrices have columns of coefficients
given by J−D, where J is all ones and D records the old vertices of
each path, one path per column. D is unit triangular by distance.
The sum of its rows indexed by neighbors is the all-ones row, so
1^t D^(-1) 1 = k_x. By the rank-one determinant identity the absolute
determinant of J−D is k_x−1. The old generators have zero new row.
After accounting for the new column basis the remaining determinant
is the old one, giving the desired factor.

### One earlier neighbor

Write p for the unique old neighbor. Extend the old paths from p by
the edge xp, with P(p,p)={p}. It is important here that the earlier
paths need not be globally shortest. Their incidence matrix D with
columns 1_(P(p,y)) on U is nevertheless unit triangular in a suitable
order. We maintain the following invariant for every root p. There is an ordering starting at p
in which the path to y uses only vertices
up to and including y. It holds on the starting cycle by distance.
For old roots append the newest vertex last. For a new root use
distance in the previous case, or put x before the order for p in
this case. This proves the invariant by induction.

Take b last in the order for p. Let w=D^(-1)1. Since p occurs in
every path and b only in its own column, sum w_y=1 and w_b=1.
The new row of R(x,y) is g_y=1−1_(P(p,y)). The vectors g_y span the
integral lattice off p. Subtract g_p to get the negatives of the
columns of D with their p entry removed. Their relation with weights
w is zero and w_b=1, so omitting g_b gives a lattice basis off p.

Add E(x,b,p) and E(p,y,x) for y in U other than p,b. The first supplies
the missing new-row coordinate p. Replace R(x,b) by the weighted sum
of the new path matrices. After subtracting the same weighted sum of
the updated R(p,y) for y distinct from p, only column x remains, equal to

    −sum_(y ≠ p) w_y (e_p − e_y).

This follows on the old columns from sum w_y g_y=0. Its entry at b
is one. Together with the new column extras this gives an integral
basis of that column. The absolute determinant does not change.
Both cases add m path matrices and m−1 extras, proving (2).

## A certificate using both insertion rules

Take a triangle 012, add 3 adjacent to 0 and 1, then add 4 adjacent
to 3. Use path 3,0,2 for the tie at the first insertion. For the
column extras use p=0 there and b=1 at the second insertion.
The determinant has absolute value one.

Consider the two letters (1,3,0,2,1) and (0,2,4,1,3). Subset BFS
with ties gives exactly two shortest words. The table lists one
representative for each internal cut in order. The notation xy/F
means (e_x − e_y) times the indicator of the displayed set F.

| cut | 010110110 | 011010110 |
|---|---|---|
| 1 | 32/4 | 30/4 |
| 2 | 02/3 | 41/3 |
| 3 | 30/4 | 24/1 |
| 4 | 01/3 | 01/3 |
| 5 | 24/1 | 02/3 |
| 6 | 01/234 | 01/234 |
| 7 | 02/134 | 02/134 |
| 8 | 04/12 | 04/12 |

The last three internal images are 01, 02 and 04. They cannot all be
adjacent pairs in a circular order. Each table column uses distinct
elements of the same graph basis. The output endpoints lie in the
corresponding prefix image and F is a union of suffix fibres, so each
entry belongs to its [cut space](shortest-cuts.md).

## Checks and scope

Run [the Python checker](check-graph-basis.py) with
`python notes/check-graph-basis.py` beside the earlier helpers.
It enumerates all connected labelled simple graphs other than paths
on three through five vertices. It checks independence modulo
1,000,003 on every combination of shortest-path ties. Successful
full rank implies rational independence. It computes exact integer
determinants for one growing completion per graph with a cycle.

| n | graphs | shortest-path assignments | growing completions |
|---|---:|---:|---:|
| 3 | 1 | 1 | 1 |
| 4 | 26 | 41 | 22 |
| 5 | 668 | 2548 | 603 |

The code also checks complete graphs through n=9 and verifies the two
certificates. The general arguments are paper proofs without formal
proof-assistant verification. No priority claim is made.

For a general automaton the missing step is to find distinct allowed
basis elements at every internal cut of a suitable shortest word, or
to prove independence by other means. Independence of path matrices
on arbitrary graphs does not by itself establish that matching.
The general square bound remains open here.
