# Compression from cliques of slow pairs

The [rotation obstruction](rotation-obstruction.md) prevents a local
charge for every cut of a shortest reset. Instead we may choose a new
word whenever the image size drops. We give a rank bound for one such
stage using the whole graph of pair distances at a chosen threshold.

This uses the Frankl–Pin sequence argument and the idea of reserving
pairs with short merging words. See Kisielewicz, Kowalski and Szykuła,
[Experiments with Synchronizing Automata](https://jakubkowalski.tech/Publications/Kisielewicz2016ExperimentsWith.pdf).
Here the space counted is generated only by the surviving cliques.
No priority claim is made.

## Bound

In a complete synchronizing automaton on n states let d(x,y) be the
minimum length merging x and y. For an integer h ≥ 0 let G_h have
edges xy with d(x,y) > h. Write t(S) for the minimum length strictly
reducing the size of S, with |S| = k ≥ 2. Thus t(S) is the minimum
pair distance within S.

Choose distinct state labels in a field with at least n elements.
Let W be the (k−2) by n matrix whose column at label x has entries
1,x,...,x^(k−3), with no rows for k=2. For each k-clique S in G_h
form a vector indexed by unordered pairs. In the fixed state order
write S = (s_0,...,s_(k−1)). Its only nonzero entries are

    v_S(s_i,s_j) = (−1)^(i+j+1) det W[S minus {s_i,s_j}],    i < j,

where brackets select columns in order and the empty determinant is 1.
Let R_k(h) be the rank of these vectors, zero for an empty family.

**Theorem.** For any k-set S and any h,

    t(S) ≤ h + R_k(h),        R_k(h) ≤ binom(n−k+2,2).

Consequently after any word of length l and rank r the reset threshold
is at most

    l + sum over k=2,...,r of min over h≥0 of (h + R_k(h)).

A jump over several sizes omits their nonnegative costs. At h=0 the
usual Frankl–Pin estimate is recovered. The field can be chosen
independently at each stage.

**Proof.** Put t = t(S). Follow a shortest compressing word until
just before the first drop. At time i < t the image S_i still has
size k and t(S_i) = t−i by replacement of the remaining word.
For 0 ≤ i < t−h these sets are cliques in G_h. Pick a pair e_i
in S_i with distance t−i. It belongs to no earlier S_j since their
minimum distances are higher. Every indicated determinant is nonzero
by Vandermonde. The rows v_(S_i) on columns e_i therefore give a
triangular minor, proving the first inequality when t > h. The other
case is immediate.

Extend each row vector to a skew matrix with zero diagonal by using
the given coordinates above the diagonal. Every column lies in ker W
by the alternating maximal-minor identity on the k−1 columns remaining
after one state is removed (expand a determinant with a repeated row).
For k=2 the constraint is empty. Choosing a basis adapted to ker W
and transforming both tensor factors puts the matrix in an alternating
block of size n−k+2. This gives the second inequality, also in
characteristic two. At h=0 fix k−2 states and adjoin any other pair.
The corresponding vectors have distinct private coordinates on the
remaining pairs, giving equality in the rank bound.

## Triple compression and missing triangles

For k=3 the vectors are oriented triangle boundaries. Thus for a graph
with m edges and c connected components including isolates,

    R_3(h) = m−n+c − dim H_1(clique complex of G_h).

Indeed the incidence kernel has dimension m−n+c, and its quotient
by the triangle boundaries is exactly first homology over the chosen
field. This identifies a loss in counting all graph cycles.

For a realizable example take G_1 to be the complete bipartite graph
with parts A,B of sizes a,b ≥ 3, plus one edge inside A. There are
exactly b triangles, independent by their edges to B. The cycle space
has dimension ab−a−b+2. The saving over this cycle count is
(a−2)(b−1), quadratic for a=b. The bound here is 1+b. This comparison
concerns two upper estimates, with no claim of sharpness.

To realize the graph number states consecutively starting at zero,
with A first and extra edge 01. Use the full cycle, the transposition
01 and one letter for every nonedge xy sending the larger endpoint
to the smaller and fixing the rest. The one-step collisions are
exactly the nonedges. The permutations generate all adjacent swaps
by conjugation, so every pair can be moved to a collision and the
automaton synchronizes.

## Verification and limit

Run [the Python checker](check-slow-cliques.py) with Python 3.10+.
It uses reverse subset BFS independently of the rank calculation
over the field of 101 elements. All 25,728 synchronizing unordered
pairs of distinct transformations on four labelled states passed
for every k and all h through the maximum compression time at that
size. Larger h are automatic. The examples (a,b) = (3,3), (4,5),
(6,6) have maximum triple compression time 2 in each case.

These are finite checks without proof-assistant formalization.
The sum of stage bounds can still be cubic by the available estimates.
Controlling the total cost across sizes remains open here.
