# Forests for simultaneous cut certificates

Let W be any shortest reset word of length L in a complete synchronizing
automaton on n ≥ 2 states. Use the rational sum-zero space V, prefix
images S_i, remaining suffixes T_i and spaces A_i of
[the cut question](shortest-cuts.md). Cuts here are internal.
Let B_i be the fibre of T_i containing S_i. Call the other fibres
exterior. Put E_i = Q minus B_i, the union of the exterior fibres.

Two observations apply throughout. For i < j the set S_i is not
contained in B_j, since deleting the intervening letters would reset.
Thus both the S_i and the E_i are distinct within their respective
lists. Also |S_i| ≥ 2 and E_i is nonempty.

## A faithful lift

For x,y in S_i and an exterior fibre F take the full matrix

    (e_x − e_y) 1_F^t.

Its restriction to V belongs to A_i. These restrictions span A_i
since differences generate the prefix image on V and exterior fibre
indicators generate the suffix row space modulo constants.
Every full matrix has zero diagonal and column sums zero.
Restriction is injective on their joint span. Indeed a matrix
vanishing on V has equal columns, and its diagonal then forces all
entries to vanish. Thus all cuts can be studied together in n columns
of dimension n−2 each, with column b supported off b and summing to zero.

## A sufficient condition covering the whole word

Fix one order of Q. For each exterior fibre F its first element b
is its pivot. For a set I of cuts and each b form a graph G_b(I)
on Q minus b. Put a clique on S_i whenever i belongs to I and has
an exterior fibre with pivot b. Count isolated vertices in c(G),
the component count. Then

    dim sum_(i in I) A_i ≥ sum_b [ n−1 − c(G_b(I)) ].       (1)

Choose a spanning forest in each graph, lifting each edge to a
matrix using its witnessing cut and fibre. In a nonzero relation
take the first pivot with a nonzero coefficient. In its column
only edges of that forest contribute, an impossibility by independence
of the incidence vectors of a forest.

In particular a sufficient condition for the square bound is that
one order have right side at least |I| for every I. Equivalently,
choose one exterior fibre and one edge on S_i per cut so that
the edges at each pivot form a forest, with parallel edges counted
as a cycle. This is [Rado's theorem](https://page.math.tu-berlin.de/~felsner/Lehre/SemMatS/Literatur/Schrijver-41%3AMatIntersection.pdf)
for the direct sum of the graphic matroids. The equivalence concerns
the forest test, not the full dimension bound. Each clique may be
replaced by a star centered at any member of S_i as this preserves
components for every I. Such a certificate uses L−1 edges in n
forests on n−1 vertices, giving L ≤ (n−1)².

For the classical Černý word the [interval description](shortest-cuts.md)
gives a certificate for every order. For each interval starting at s
use the edge from s to s+1 with the first point b past the interval
as singleton exterior fibre. At fixed b the edges form the path
through the other n−1 points in cyclic order.

## An unconditional bound for large prefix images

For any I let q_k be the rational rank of the full indicators 1_(E_i)
for i in I with |S_i| ≥ k. Independently of the order above,

    dim sum_(i in I) A_i ≥ sum_(k=2 to n−1) q_k.            (2)

Scan the cuts by decreasing size of S_i, keeping an indicator when
it extends the previous span. Each kept indicator contributes an
independent block of |S_i|−1 dimensions by taking all prefix
differences against that indicator. This uses the faithful lift and
the fact that the indicator is a sum of exterior fibre indicators.
Counting each contribution once at each eligible k gives (2).

**Theorem.** For n ≥ 6 all cuts with |S_i| ≥ n−2 simultaneously
admit independent rank-one representatives. This includes arbitrary
alphabet sizes and arbitrary suffix partitions.

Take any subset I of these cuts. Write q for the rank of its full
exterior indicators and a for the number of images of size n−1.
The latter give distinct singleton indicators. Thus (2) gives at
least (n−3)q+a. Every indicator has weight one or two. Projection
onto q suitable coordinates is injective on their span by a nonzero
minor. The projections are distinct, nonzero and still of weight
at most two. If q < n then

    |I| ≤ q(q+1)/2 ≤ (n−3)q.

If q = n, count the distinct size n−2 prefix images directly to get

    |I| ≤ n(n−1)/2 + a ≤ (n−3)n + a.

This proves the dimension inequalities for every subset and hence
the theorem by Rado applied to rank-one generating sets.

For n ≥ 7 a deficient set meeting this early segment must include
at least n−3 cuts outside it. Indeed for nonempty I above and q < n
the surplus is at least (n−3)q−q(q+1)/2. This concave quadratic
has minimum on 1 through n−1 at an endpoint, giving at least n−4.
For q=n the surplus is at least n(n−5)/2, also sufficient.
Adding at most n−4 further cuts cannot create a deficit for this set.
This last observation does not control subsets consisting solely
of later cuts.

**Mixed corollary.** For n ≥ 7 take all early cuts above together
with any min(n−4,8) or fewer additional [tight cuts](tight-pairs.md).
They simultaneously admit independent representatives. Subsets
meeting the early segment are covered by the surplus argument.
Subsets of the additional cuts alone are independent by the
eight-cut result. Rado now applies to the entire union. The same
argument allows up to n−4 additional cuts whenever their own
independence has been certified separately.

## Why the order matters

On states 0,1,2,3 use the two transformations (0,2,1,1) and
(2,1,3,0). Subset BFS gives the shortest word 01011010.
With order 0,1,2,3 the cuts 2,3,4 can only use pivot 0,
from exterior fibres {0}, {0,3}, {0,2}. Three edges cannot fit
in a forest on the other three vertices. With order 1,2,3,0 a
certificate for cuts 1 through 7 is

    pivot     3   0   3   2   2   1   0
    edge     01  12  12  13  01  02  23

Thus a fixed order can fail even on an actual shortest word.

## Reproduction and limits

Run [the checker](check-forest-cuts.py) with
`python notes/check-forest-cuts.py`. It uses the [earlier BFS and
rank helpers](check-shortest-cuts.py). After a greedy attempt it
searches for exchanges along forest paths. Success is checked
independently by testing membership, one edge per cut and full
incidence rank modulo 1,000,003 at each pivot. On failure it checks
that the reached cuts violate the component inequality for that order.
The search tries the natural order and up to eleven seeded shuffles.

| n | shortest words tested | certified in natural order | certified after reordering |
|---|---:|---:|---:|
| 2 | 6 | 6 | 0 |
| 3 | 354 | 354 | 0 |
| 4 | 36900 | 36856 | 44 |
| 6 | 2766 | 2763 | 3 |
| 7 | 3090 | 3090 | 0 |
| 8 | 3430 | 3430 | 0 |
| 9 | 3574 | 3573 | 1 |
| 10 | 3664 | 3664 | 0 |

The first three rows exhaust unordered pairs of distinct transformations
on labelled states and all shortest words. The others use the
[same sample protocol](tight-pairs.md) of 3,000 inputs per size,
seed 732 and at most two shortest words per input. The classical
words also passed in natural order through n=20.

[Lean with Std 4.33.1](ForestCuts.lean) covers the equal-column
implication and two numerical inequalities for the early segment.
The linear algebra, graph and combinatorial arguments are paper proofs.
No priority claim is made. It remains open here whether every
synchronizing automaton has some shortest word and some order passing
the forest test. The lower bounds (1) and (2) may overlap and cannot
simply be added to each other or to the [terminal estimate](tight-pairs.md).
No new general reset threshold bound follows yet.
