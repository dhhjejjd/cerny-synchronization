# Independent representatives for separated pairs

The [terminal rank bound](tight-pairs.md) allowed a loss of up to
floor(n/6) for a prescribed list of matrices. We can remove the loss
if the suffix functional is allowed to vary. In fact a single exterior
fibre at each cut suffices, even over the two-element field.

## Statement

Take a finite ordered list of pairs e_i={x_i,y_i} of distinct states
and partitions P_i of a finite set Q. Each P_i has at least two blocks.
Its block B_i contains both ends of e_i. Suppose that for i < j,

* if the edges share an endpoint, P_j separates the ends of e_i,
* if P_j has two blocks, it separates the ends of **every** earlier edge.

In particular the edges are distinct. There exist blocks F_i of P_i
other than B_i such that the matrices

    (e_(x_i) − e_(y_i)) 1_(F_i)^t

are linearly independent over GF(2), and the same choices work over
the rationals. Here e_(x) denotes a coordinate vector. Independence
holds also on the sum-zero space V. Indeed every matrix has zero
diagonal, so a linear combination vanishing on V has equal columns
and hence vanishes everywhere. This is the [faithful lift](forest-cuts.md).

## Consequence for shortest reset words

For a shortest reset of length L, let S_i be the image after i letters
and let P_i be the fibre partition of the remaining suffix. An internal
cut is tight if some pair in S_i needs L−i letters to merge. Choose
**any** such pair at every tight cut. Every later suffix separates that
pair by its length. The theorem thus gives simultaneous independent
representatives from the original [cut spaces](shortest-cuts.md) for
the entire tight terminal segment, including every two-state prefix
image. The fixed indicators of B_i in the earlier rank estimate have
not been proved independent.

The theorem also applies to any selected cuts with pairs satisfying
the two displayed separation requirements, regardless of tightness.
In particular one may take a maximum-distance pair at each selected
cut i if its distance exceeds L−j for the next selected cut j.
The last cut can use any distinct pair in its image.

## Proof

Work over the field of rational functions over GF(2) with a separate
indeterminate t_(i,F) for every exterior block at every index. Set

    f_i = sum_(F ≠ B_i) t_(i,F) 1_F,
    X_i = (e_(x_i) − e_(y_i)) f_i^t.

If the X_i are independent, a full minor of the flattened matrices
is a nonzero polynomial. Expanding by multilinearity gives a nonzero
minor for some choice of one exterior block per index over GF(2).
The corresponding integer minor is odd and hence nonzero over Q.

Suppose instead that there is a minimal dependent sublist. Use its
edges to form a simple graph G on their endpoints, dropping unused
vertices. Fix a nonzero relation. Every coefficient is nonzero.

**Local uniqueness.** At any vertex x, list the incident edges in
time order with opposite ends z_1,...,z_d. Their d functionals have
rank at least d−1. To see this, specialize all parameters to one.
Each functional becomes 1−1_B for its own block B. A relation with
coefficients a_j would give

    sum_j a_j 1_(B_j) = (sum_j a_j) 1_Q

using local indices. Evaluation at z_k determines a_k once the sum
and the earlier coefficients are known. Indeed z_k belongs to B_k
and to no later incident block. Thus the kernel has dimension at
most one at this specialization, and a nonzero minor remains nonzero
as a polynomial. The row of the fixed global relation at x supplies
a nonzero local relation, so every local relation is proportional
to it. Degrees one and two are impossible. For degree two the two
specialized functionals are nonzero and the second takes value one
at z_1 where the first vanishes.

**Connectivity.** The graph is connected by minimality, since different
components use disjoint rows. It has no articulation vertex x. Otherwise
retain only the edges of one component of G−x together with its edges
to x. Their partial relation vanishes off row x, and the sum of the
rows is zero for each matrix. It therefore vanishes at x as well,
contradicting minimality.

**Edges whose endpoints can be removed.** Suppose e=xy and G−{x,y}
is connected. Every matrix in the span of the other X_i supported
on rows x,y belongs to a space of dimension at most one. Indeed,
at each other vertex the coefficients must be a scalar multiple of
the fixed relation on its star. These scalars agree along every edge
between other vertices, since the shared coefficient of the fixed
relation is nonzero. Connectivity forces one common scalar. Every
edge except e touches such a vertex, by simplicity.

Now each individual exterior block matrix for e lies in the span
of the others. To justify this, let the sublist have size s. The
other s−1 matrices are independent. Every size-s minor vanishes
identically and is linear in the parameters belonging to e, which
occur nowhere else. Taking the coefficient of each parameter gives
the same vanishing with its individual block matrix substituted.
Thus adjoining that matrix does not raise rank. As these block
matrices are independent by disjoint supports, e has just one
exterior block. Its partition has exactly two blocks.

**Counting the two-block edges.** On any vertex set U, at most |U|
edges with both ends in U can have two-block partitions. In time
order each such partition properly two-colours the earlier edges
of this list and gives equal colours to its own endpoints. If an
edge joins already connected vertices, their connecting path is
even, so it creates an odd cycle. This is possible only for the last
edge of the list. All others form a forest. This is the counting
argument in [Pivot orders](pivot-orders.md).

**Graph lemma.** In a finite simple connected graph of minimum degree
three without articulation vertices there is a set U containing more
than |U| edges whose endpoint deletion leaves the graph connected.

If every edge has this property take all vertices and use the degree
sum. Otherwise, among edges xy whose endpoint deletion disconnects
the graph, choose a smallest component C over all these deletions.
Every component of G−{x,y} touches both x and y, since neither is an
articulation vertex. Put U=C together with x,y.

Every edge uv inside U except xy has the desired property. After
removing u,v at least one of x,y remains, and all surviving vertices
outside C are connected via the remaining endpoint or the edge xy.
Any other component would lie strictly inside C, since uv touches C.
That contradicts the minimal choice of C.

Write k=|C|. A singleton C is impossible by minimum degree. Let b
count the edges from C to x,y, so b ≥ 2. The number of edges in U
other than xy is at least (3k+b)/2, greater than k+2 for k ≥ 3.
For k=2 both vertices of C must touch each other and both endpoints,
giving five edges on four vertices after excluding xy. This proves
the lemma.

Apply the lemma to G. Its indicated edges must all have two-block
partitions, contradicting the count on U. This rules out the
minimal dependent sublist and proves the theorem.

## Verification and scope

Run [the checker](check-separated-pairs.py) with
`python notes/check-separated-pairs.py` from the repository root.
It imports the preceding pair-distance and shortest-word helpers.
It constructs binary representatives by exchanges and rechecks
membership and independence using bitwise Gaussian elimination.
A synthetic triangle tests a required exchange. The graph lemma is
also checked on all labelled graphs satisfying its hypotheses at
4, 5 and 6 vertices, respectively 1, 26 and 1,858 graphs.

The word checks use the [earlier protocol](tight-pairs.md) with the
first maximizing pair at each tight cut. All 37,260 words in the
exhaustive runs and 16,524 words in the sampled runs passed, as did
the classical words from n=3 through 20. These are finite checks.
The proof above is a mathematical argument without proof-assistant
formalization. No priority claim is made.

The result is stronger than the previous terminal estimate for
freely chosen representatives. The argument does not supply a common pivot
order. The [deletion-minimal examples](pivot-orders.md) have only
two-block suffixes and more than n internal cuts, so the counting
argument prevents applying this pair selection to all their cuts
even though their matrices admit independent representatives.
More generally distinct pairs give at most n(n−1)/2 indices, short
of the n(n−2) needed on the classical equality family for n>3.
A proof for the remaining cuts must accommodate repeated pairs or
use additional structure. No general square bound is obtained here.
