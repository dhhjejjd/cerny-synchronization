# Shared cycles in cut spaces

The [chain note](chain-cuts.md) gave a rank formula when each edge
belongs to at most one simple cycle. Here we treat overlapping cycles.
Even on a classical shortest word, checking all simple cycles separately
can miss a quadratic loss for a **fixed choice of representatives**.
The same cuts and output pairs permit a change of functionals that
removes the entire loss.

## Edge spaces and the full cut question

Work over a field K. At an internal cut i of a shortest reset word,
S_i is the prefix image, and the exterior fibres are the fibres of
the remaining suffix disjoint from S_i. For a set I of cuts put

    W_xy = span { 1_F : i in I, x,y in S_i, F exterior at i }.

These are full functions on Q vanishing at x and y. Let R(W) be the
dimension of the sum over unordered pairs of

    (e_x − e_y) W_xy.

This is exactly the dimension of the sum of the [cut spaces](shortest-cuts.md)
over I. Indeed the differences and the exterior indicators generate
the two factors at each cut. All lifts have zero diagonal, so vanishing
on the sum-zero space forces equal columns and hence the zero matrix.

A different application uses only the chosen output pair and chosen
functional of each cut to build W. Then R(W) is the rank of that list.
In both applications the kernel of the map from the direct sum of
the W_xy to matrices consists of vector-valued circulations. Orient the
edges arbitrarily. The signed sum at each vertex must vanish since it
is the row there. Thus the kernel dimension is sum dim W_xy minus R(W).
For a fixed list one must also count any dependencies within each edge.

## Removing a vertex

At x write U_y = W_xy for its incident spaces. On the remaining vertices put

    W'_(yz) = W_yz + (U_y intersect U_z).

Let L be the kernel of summation from the direct sum of the U_y into
the function space. Let D be spanned by transfers, putting f at y
and −f at z for f in the intersection of their two spaces. Then

    0 ≤ R(W) − dim(sum U_y) − R(W') ≤ dim L − dim D.        (1)

Project the matrix span onto its row at x. The image has dimension
dim(sum U_y). Orient incident edges outward. Its kernel consists of
the old nonincident span plus the matrices with rows −f_y on the
remaining vertices for tuples in L. Restricting these tuples to D
gives exactly the updated span for W'. Passing from D to L can add
at most their dimension difference. This proves (1).

Consequently summing the local image dimensions during successive
eliminations gives a lower bound. The sum of the local upper errors
bounds the gap. The order can be chosen separately for each I.
If the lower bound is at least |I| for every I in the full cut
application, the independent-transversal criterion of
[the forest note](forest-cuts.md) gives the square bound for that word.

The update is exact at degree at most two, and more generally if the
incident spaces are spanned by subsets of a common basis. In the latter
case resolve the zero sum coordinate by coordinate into transfers.
In particular any sequence eliminating vertices of current degree at
most two, counting the new edges, gives the exact rank if it runs to
completion. These are paper statements over any field.

## Several paths between two vertices

For a graph consisting of internally disjoint paths between two
terminals, put H_j equal to the intersection of edge spaces on path j.
Orient all paths in the same direction. A circulation is constant on
each path, and the resulting values in H_j must sum to zero. Its dimension is

    sum_j dim H_j − dim(sum_j H_j).                         (2)

Each simple cycle uses exactly two paths. Thus pairwise zero intersections
need not suffice. The elimination above is exact here by removing path
interiors first. It combines parallel contributions by taking their span.

## Quadratic loss invisible on individual cycles

For every t ≥ 1 use n=10t states in the classical Černý automaton with
a adding one modulo n and b sending n−1 to 0 and fixing the rest.
In the classical shortest word

    b (a^(n−1) b)^(n−2)

every proper cyclic interval of size at least two occurs once as an
internal image and all points outside it are singleton suffix fibres.
See the [interval argument](shortest-cuts.md). We use 5t² cuts.

For each j from 0 to t−1 take vertices A,B,C,D at offsets 2,3,4,5
from 6j. Use the following five pairs in the indicated order, numbered
h=0,...,4. The three columns of functions X_k,Y_k,Z_k are the single
coordinate indicators at 7t+k, 8t+k, 9t+k respectively, for 0 ≤ k < t.

| h | output pair | chosen function | repaired function |
|---|---|---|---|
| 0 | AB | X_k | X_k |
| 1 | AC | X_k | X_k |
| 2 | BC | X_k + Y_k | Z_k |
| 3 | BD | Y_k | Y_k |
| 4 | CD | Y_k | Y_k |

For each j,h,k take the cut with ordinary inclusive interval
[6j+h, 6t+k]. These cuts are distinct, contain the indicated endpoints,
and exclude every indicated coordinate. For a fixed pair they form a
chain. The table therefore gives allowed representatives, using a
sum of two exterior indicators on the original direct edge. The
example does not require a dependence among single-fibre choices.

In each component the terminals B,C are linked via A, directly,
and via D. Write X,Y,Z for the spans of the respective coordinate lists.
Before repair the three path spaces are X, span of the X_k + Y_k, and Y.
They have pairwise zero intersections. All edges have independent
internal lists, and every simple cycle passes the zero-intersection
test. Yet (2) gives loss 3t−2t=t in each component. The components
have disjoint output rows even though they reuse the same input
coordinates. In total the rank is 4t² out of 5t², a loss of n²/100.
After repair the path spaces X,Z,Y form a direct sum. Rank is 5t².

This shows a quadratic blind spot for a prescribed list, not a
deficiency of the sum of the corresponding cut spaces. Nor is the
constant claimed optimal.

## Checks and open scope

Run [the Python checker](check-shared-cycles.py) with
`python notes/check-shared-cycles.py` from the repository root.
It uses the earlier subset BFS and prefix/suffix helpers. It verifies
all selected intervals and singleton fibres for t=1 through 6, and
compares path elimination to direct binary rank on one component of
each size before and after repair. All components have the same table.

For the full cut application it enumerates all shortest words for
unordered pairs of distinct transformations on labelled states of
sizes 2, 3, 4. Every nonempty subset of internal cuts is tested.
Counts are per word and subset, including repeated space configurations.

| n | words | subsets | natural order below binary rank | natural order below subset size | best order below binary rank |
|---|---:|---:|---:|---:|---:|
| 2 | 6 | 0 | 0 | 0 | 0 |
| 3 | 354 | 396 | 0 | 0 | 0 |
| 4 | 36900 | 187656 | 408 | 24 | 0 |

The program tries all orders when the natural order falls short of
direct rank. All direct binary ranks were at least the subset size.
With `--sample` the checker also uses the earlier permutation and
perturbed-permutation generator, 3,000 inputs per size, restarting
seed 73 at each size. For each synchronizing input it takes the first
BFS shortest word and draws five subsets by independent fair bits,
using the same random stream for inputs and subsets. Empty draws
are skipped. For n=5,6,7,8 the counts of nonempty draws were 8,806,
9,870, 11,027 and 11,460. Natural order was strictly below binary
rank on 27, 53, 91 and 101 draws respectively. Trying further orders
reached binary rank on all of them. This uses a potentially factorial
search and does not give a single order working for all subsets.

The binary ranks lower-bound rational ranks by integer minors.
The computations do not establish exact elimination over the
rationals on these inputs. There is no proof-assistant formalization
here and no priority claim. It remains open here whether adaptive
elimination always suffices for a suitable shortest word. No general
reset threshold improvement is claimed.
