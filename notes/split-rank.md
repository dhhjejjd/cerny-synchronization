# Recovering dimensions by splitting the output states

The [forest score](forest-layers.md) F uses only the dimensions of
the adjacent suffix spaces. The [decoder examples](layer-obstruction.md)
show that this loses essential information. Here is a refinement using
their actual functions. It detects **every strict improvement** over F
and decides the dimension inequality exactly whenever F is one short.
Larger deficits remain a separate problem.

## A recursive lower bound

Fix any selection I of positions of a shortest reset word. Use
W_i = B_i + B_(i+1), the sum of the two suffix function spaces modulo
constants, and r_i = dim W_i. The prefix image S_i supplies all output
differences on S_i. Write R for the dimension of the sum of the spaces

    C_i = span { (e_x − e_y) ⊗ f : x,y in S_i, f in W_i }.

All arguments below work for arbitrary such sets and spaces over any
field with |S_i| at least two and r_i positive, as for these cuts. For disjoint A,B put

    w(A,B) = dim sum { W_i : S_i meets both A and B, i in I }.

Recursively split the output states into two nonempty parts down to
singletons. Score each split A | B by w(A,B), and let H be the largest
total score. Thus H on a singleton is zero, and the recurrence on X
maximizes H(A)+H(B)+w(A,B) over bipartitions of X. Always use the
original input functions on all states, even deep in the recursion.

**Lower bound.** H ≤ R. At a split take a basis of the crossing
function space from its generating lists and lift each basis element
using a witnessing output pair across the split, oriented from A to B.
Summing the output rows in A recovers these functions and kills all
descendant contributions in either child. Independence follows by
induction since the two child spans have disjoint output supports.
This extends [single-row elimination](opposite-orders.md), obtained
by repeatedly splitting off one vertex.

## Fundamental cuts of a maximum forest

Build a maximum-weight spanning forest T from the cliques on S_i,
with an edge from i having weight r_i. Keep the source of each forest
edge e and denote its function space by W_e. The sum of edge weights
is F by the [layer argument](forest-layers.md). For a forest edge e
let A_e,B_e be the two sides of its own component after removing e.
Define

    g_e = w(A_e,B_e) − dim W_e ≥ 0.

For nonempty T let D be its largest component diameter in edges.

**Theorem.**

    F + max_e g_e ≤ H ≤ R ≤ F + sum_e g_e,
    D (H − F) ≥ sum_e g_e.

When T has no edges all three scores vanish.

To see the first lower bound, separate the components first, then
split the component of the chosen edge along that edge. Recursively
remove the other tree edges in any order. Every remaining edge still
witnesses its own weight at its split. At the chosen edge we gain
exactly g_e above its weight.

For the upper bound use the forest differences as output coordinates
on the sum of the component difference spaces. Each generator expands
along the unique path between its endpoints. Its coordinate at e is
zero unless that path crosses e, in which case it is the input
function up to sign. Thus the projection of the matrix sum to this
coordinate has dimension w(A_e,B_e). Sum these dimensions.

For the diameter estimate remove the edges in uniform random order,
splitting the current piece containing each edge. At each e fix a
basis of W_e and extend it by g_e functions from the crossing lists.
For each added function fix a witnessing path through e. If e comes
first on this path, both endpoints are still in the same piece just
before the split and the function contributes there. This event has
probability at least 1/D. The surviving extensions at e are independent
modulo W_e. Linearity of expectation proves the claim.

In particular R = F exactly when all g_e vanish, equivalently when
H = F. No optimization over split trees is needed to decide this.
For F = |I|−1 the dimension inequality R ≥ |I| holds exactly when
one fundamental cut has positive gain. For larger deficits, a single
positive gain need not suffice.

**A restriction on minimal forest failures.** Suppose I is minimal
with F < |I| and the actual dimension also fails. Then F = R = |I|−1.
For each i there must be some other j with W_i contained in W_j.
Indeed removing i leaves F unchanged, so we can take a maximum forest
avoiding i. Every pair in S_i is connected there, since dropping i
cannot decrease any layer rank. Along its path each edge space must
contain W_i by zero gain. In particular every maximum-height position
must have another position with the identical function space. This
uses minimality for the forest test. Minimality for the true dimension
test alone does not imply that hypothesis.

## One split tree for the whole word

A fixed split tree also gives an independent-transversal test. Offer
each position its functions in a separate copy of the input dual at
each node whose two children its image meets. The rank of the lists
for I is exactly the split score for that tree. A simultaneous
independent choice lifts by the same row-sum argument. The full
[dimension criterion](eleven-slots.md) also allows different trees
for different I.

For the entire binary family of [layer obstructions](layer-obstruction.md),
one tree suffices. First separate the phase classes, then inside each
phase peel off the last vertex successively in the order 0,1,3,2.
Use the ten pairs and eight-input masks in the previous note. At the
later endpoint of each pair the lists of masks are

    1     32 132 168 28
    3     198 106
    2     66 106 172 32

Each row list is independent modulo two. The masks are restrictions
of actual functions on a common eight-state input set within each
group, normalized at its first state. Every phase needs at most a
subset of these ten choices. Thus the same tree passes all selections
simultaneously, including position zero, for every scale k ≥ 6.

## Checks and limitation

Run [check-split-rank.py](check-split-rank.py) with Python 3.10+ and
assertions enabled. It checks the templates, finds a full-word
single-row certificate for the three machines below and compares the
scores for all 511 nonempty subsets of the nine distinguished boundaries
in each. The table uses GF(2). The last two columns count subsets.

| states | F on nine | H on nine | R on nine | H = R | H > F |
|---|---:|---:|---:|---:|---:|
| 24 | 8 | 15 | 15 | 495 | 450 |
| 264 | 8 | 16 | 16 | 510 | 450 |
| 336 | 8 | 16 | 16 | 510 | 450 |

The gap can persist over the rationals. For the 264-state word take
boundaries after commands 1,4,5,8,9. Exact rational elimination gives
H = 13 and R = 14. Every output lies on the four empty-phase states,
so deleting unused leaves and suppressing empty splits preserves the
score. The four-state recurrence therefore covers every split tree.
The gap does not violate the required inequality for five positions.

These are paper arguments and finite checks without proof assistant
formalization. It remains open here whether the enlarged dimension
inequalities always hold on some shortest word. The new bounds do
not settle the general Černý conjecture.
