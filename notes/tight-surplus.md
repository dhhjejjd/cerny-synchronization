# Extra dimensions on the tight segment

Use the [enlarged spaces](eleven-slots.md) of a shortest reset word
of length L on n states. For each tight internal cut h choose one
witness pair of merging distance L−h as in the
[triangular construction](triangular-reserve.md). For any nonempty
selection K of tight cuts, let G be the simple graph of their chosen
pairs, with unused vertices omitted. Put k = |K| and v = |V(G)|.
Write alpha and chi for its independence and chromatic numbers.

**Theorem.** Over the rationals the joint dimension of the C_h for
h in K is at least k + s, where s may be taken to be

    max(alpha, floor(chi²/8), 3 if k ≥ 9 and 0 otherwise).

In fact the proof uses only one output difference per tight cut.
It also works over GF(2). Since v ≤ alpha chi, the surplus grows
without bound with v. More explicitly v ≤ s sqrt(8(s+1)).

**Mixed selections.** Any number of tight cuts and at most three
other internal cuts admit simultaneous independent rank-one
representatives. For n ≥ 9 the three other positions may include
position zero. There is no nesting condition. Indeed test every
subselection. Up to eleven positions use the earlier
[eleven-position theorem](eleven-slots.md). For twelve or more,
at least nine are tight and they alone supply the required joint
dimension. Apply [Rado's theorem](shortest-cuts.md) to rank-one
bases. The mixed conclusion inherits the computer-assisted part of
the earlier result.

## A row bound

Let B_t be the row space of the remaining suffix T_t on the sum-zero
space. At the edge e = xy chosen at h take the matrix space

    (e_x − e_y) ⊗ (B_h + B_(h+1)),     r_e = dim(B_h + B_(h+1)).

The integer r_e is at least the number of fibres of T_h, hence at
least two. Indeed B_h has dimension one less than this number, and
T_(h+1) separates x and y whereas T_h merges them. Also T_h properly
colors all edges chosen strictly earlier in time, by their merging
distances. T_(h+1) properly colors those edges and e.

Choose any vertex order. At x let u_x count edges from x to earlier
vertices and let m_x be their maximum r_e, or zero for an empty list.
The joint dimension is at least

    sum_x max(u_x,m_x) = k + sum_x max(0,m_x−u_x).            (1)

Indeed these edges supply at least m_x dimensions on output row x.
They also supply at least u_x by the same-row triangular minor of
the [previous proof](triangular-reserve.md). Use the larger bound
at each x. The chosen matrices have no rows later than x, so taking
the last contributing row proves independence across rows.

Let S be the maximum extra sum on the right of (1). Appending
vertices to an initial order never decreases the extra sum.

## Two ways to order the vertices

Given an independent set Y, process the vertices outside Y one at
a time, immediately inserting all their as yet unlisted neighbors
in Y. Every member of Y has exactly one earlier neighbor at insertion
and contributes at least one extra dimension. Any specified incident
edge to a member of Y can be used first by starting at its outside
endpoint. Thus S ≥ alpha.

For a second order, repeatedly take the chronologically latest edge
in the graph induced by the as yet unlisted vertices and append both
endpoints. Before step j, deleting 2(j−1) vertices has reduced the
chromatic number by at most 2(j−1). The suffix just after that edge
properly colors the remaining graph. Hence its edge weight is at
least chi−2(j−1)−1, using the dimension of that suffix row space.
The second endpoint has at most 2j−1 earlier neighbors. It contributes
at least max(0, chi−4j+2) extra dimensions. Whenever this expression
is positive there must still be an edge. Summing gives floor(chi²/8).

## Three extra dimensions from nine edges

Suppose k ≥ 9 and S ≤ 2. Then alpha ≤ 2. Call an edge high if
r_e ≥ 3. Every endpoint of a high edge must be universal. Otherwise
take that endpoint and a nonneighbor as Y in the first order above,
starting with the high edge. The endpoint contributes at least two
extra dimensions and the nonneighbor at least one. High edges are
also a matching. Two sharing a vertex could be ordered with their
common vertex first and the other endpoints next, giving gains at
least two and one.

Delete the high matching and, if present, the chronologically last
low edge. The remaining graph is bipartite, since that low edge has
a two-fibre suffix coloring all earlier low edges. Write m for the
size of the high matching.

* If m = 0, each bipartition class has at most two vertices except
  possibly one class with three due to the deleted edge. Thus v ≤ 5
  and k ≤ 2 times 3 plus one.
* If m = 1, at least one of the two universal endpoints is untouched
  by the deleted low edge. Its neighbors outside the matching lie
  together in the opposite class. There is at most one edge among
  them in G. Four such vertices would contain an independent triple,
  so there are at most three, giving k ≤ 1+6+1 = 8.
* If m ≥ 2 and there is another vertex, the 2m universal endpoints
  and that vertex form a clique. Making it bipartite needs at least
  m² deletions, since the two parts support at most m(m+1) crossing
  edges. But m² > m+1. If only the endpoints occur, the clique on
  2m vertices needs at least m(m−1) deletions. This exceeds m+1
  for m ≥ 3, and for m = 2 there are only six edges.

All cases contradict k ≥ 9. This proves the third bound by hand.

## Checks and limits

Run [check-tight-surplus.py](check-tight-surplus.py) with Python
3.10 or newer and assertions enabled. The graph check enumerates
24,864 bipartite completions with a prescribed matching and at most
one extra edge. Each part has at most four vertices under alpha ≤ 2,
since a matching plus one edge is bipartite within the part. Thus
5 through 8 vertices suffice. Adding all crossing edges preserves
the required universal endpoints and cannot increase alpha.

The second check computes (1) by dynamic programming over vertex
subsets and compares it with binary matrix rank for the chosen edge
spaces. It checks all edge subsets for the rows with at most 12 edges.

| word | tight edges | optimized (1) | binary rank |
|---|---:|---:|---:|
| classical n = 4 | 6 | 9 | 9 |
| classical n = 5 | 10 | 16 | 16 |
| classical n = 8 | 28 | 49 | 49 |
| classical n = 13 | 78 | 144 | 144 |
| [timer](delay-obstruction.md) n = 20 | 12 | 46 | 49 |

Even when the whole tight family spans the ambient space, a small
subfamily can have much less slack. For arbitrary mixed selections,
one must still control subsets with many non-tight positions relative
to their selected tight graph, including purely non-tight selections.
No general square bound or proof assistant verification is claimed.
