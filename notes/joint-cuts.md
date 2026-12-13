# Joint projections for a forest deficit of arbitrary size

Use the [adjacent suffix spaces](eleven-slots.md) of a shortest reset
word. At position i, S_i is the prefix image, W_i the sum of the two
adjacent suffix row spaces modulo constants, and C_i consists of the
sum-zero output differences on S_i tensored with W_i. For a selection
I let R be the dimension of the sum of C_i and F the
[forest-layer score](forest-layers.md). We work over the rationals
or any fixed field.

**Theorem.** If d = |I|−F > 0, the test R ≥ |I| can be decided by
jointly projecting onto at most d forest coordinates at a time.
The coordinates must be selected adaptively or optimized. In
particular a recursive partition bound with at most d+1 children
per node decides the inequality exactly. This is a decision result.
The numerical lower bound may still differ from R.

## Joint gain

Use the maximum forest T of the [binary split bound](split-rank.md).
Write W_e for the space attached to the retained copy of edge e.
In the basis of forest differences the matrix span M contains the
direct product N of these W_e in their individual coordinates.
Its dimension is F. Thus M/N is a subspace of the product of the
coordinate quotients by W_e and has dimension R−F.

For a set J of tree edges, delete J and let P be the resulting
partition into connected components, including isolated vertices.
Sum output rows within each block of P. Let q(P) be the dimension
of the image of M. This is computed by replacing each S_i with
the set of blocks it meets and retaining the original W_i. Then

    g(J) = q(P) − sum_(e in J) dim W_e

is exactly the projection rank of M/N onto the J coordinates.
Indeed summing rows kills the retained tree edges outside J.
The edges in J become a forest after contracting all other edges,
so their differences give independent coordinates. Subtracting
their individual W_e dimensions passes to the quotient.

In particular g is monotone and submodular, as it is the dimension
of the span of the coordinate functionals restricted to M/N.
It is essential to take joint ranks. For example, if a single
residual direction has two nonzero coordinates, each separately
has rank one but the joint projection still has rank one.

Start with J empty. Inspect tree edges in any order and keep an
edge exactly when it increases g. Stop successfully as soon as
g reaches d. Every accepted edge increases g by at least one.
A rejected edge can never become useful later by submodularity.
If all edges have been inspected without reaching d, the final
gain equals R−F and the inequality fails. Each trial uses at most
d coordinates, with at most |T| trials. No claim about total
running time relative to direct elimination is needed.

**Restriction on failure.** If R < |I|, at most d−1 accepted edges
suffice to project M/N injectively. Remove them. Whenever x,y in
S_i remain in the same tree piece, W_i is contained in W_e at
every edge of their path. Indeed their difference times any f in
W_i projects to zero on the accepted coordinates, so it belongs
to N. In particular if d pairwise edge-disjoint paths each join
two states of some S_i and each have an edge missing some function
of that W_i, the dimension inequality must hold. The paths can
come from different positions.

## A bound for all selections

For an integer b ≥ 2 define H_b by recursive splits into two through
b nonempty children, ending at singletons. At a node X, restrict each
S_i to X and project its output differences to the child blocks by
summing rows. Score the dimension of the resulting joint span, with
input functions unchanged. Add the scores of all nodes and maximize
over the trees. H_2 is the previous binary split score.

    R ≥ H_b ≥ min(R, F+b−1).

For the upper bound, the two-child argument extends verbatim by
rank-nullity. The projection kills descendant contributions, and
the child spans use disjoint output rows. For the lower bound,
separate the initial forest components by binary splits. Use the
greedy procedure with target b−1, accepting at most b−1 edges.
Within each original component split at once into the pieces left
after deleting those edges, skipping the split if nothing was
deleted there. There are at most b children. These projections
together give q(P), as no S_i meets two original components.
Further binary splits along the unremoved forest edges recover
at least the sum of their weights. This gives F+g(J) as required.

For a word of length L, let D be the number of positions left
unmatched by a **maximum** partial forest-layer packing. Then

    D = max_I (|I|−F(I)).

Indeed any partial packing misses at least that many positions.
Conversely add that many independent dummy vectors in a disjoint
space, available to every position. Rado's theorem applied to the
layer lists augmented by these vectors gives the reverse inequality.
Use b = max(2,D+1). The previous bound gives the exact identity

    max_I (|I|−H_b(I)) = max_I (|I|−R(I)),

since every positive deficit for R is attained exactly and all
selections passing the dimension test also pass the split test.
Include the empty selection. The split tree may depend on I. This
does not give a uniform bound on D or show that the right side is
zero on some shortest word of every automaton.

## The binary decoder family has exactly one missing layer choice

Consider all scales k ≥ 6 of the [binary examples](layer-obstruction.md).
The nine internal command boundaries have score eight. We show
**deleting any one of them makes the entire word packable**.
Consequently D = 1, and every failing layer selection contains
all nine boundaries.

Index commands by i from 0 through 9. At a position strictly inside
a code let p be the nonempty proper prefix of that code already
read. Starting with all data in empty phase shows that the prefix
image contains the base prefix data in phase p. Use these choices
of output pair and layer within that phase.

    i       0   1   2   3   4   5   6   7   8   9
    pair   01  02  03  01  02  03  01  23  13  12
    layer   2   2   2   1   1   1   3   3   3   4

Each layer is a forest. Every phase uses only a subset of the
table, since each command has at most one occurrence of a given
proper prefix. Distinct phases have disjoint output states.

To check availability, recall that the height at an internal
position is at least the image size of the current suffix, hence
at least two. For i = 7,8 the current suffix from phase p realizes
the base suffix at boundary i, which has three images. At i = 9
the current suffix from empty phase skips the final c, leaving
all four data unchanged. With one bit already read this uses the
short c, and after two or more bits there is no remaining marker.

At i = 6 the command is d. With two or more bits read, starting
from empty phase skips d, leaving the three-image base suffix
after d. With just one bit read the **next** suffix already has
at least three images by the same argument. The current suffix
also separates datum 0 in phases empty and single zero, which
the next suffix identifies. Indeed the current suffix applies
short d (acting by c) or full d, sending 0 to 0 or 2, separated
by the following base suffix. The next suffix skips d or applies
c, both fixing 0. Thus the current function space contributes
at least one dimension beyond the next, giving height at least
three here too.

The eight remaining internal boundaries pack in empty phase by
the finite nine-boundary check in the previous example. Position
zero has the whole state set available and can join empty phase
to another phase by one edge in layer one. This cannot form a
cycle, completing the packing.

## Checks and a strict improvement

Run [check-joint-cuts.py](check-joint-cuts.py) with Python 3.10+
and assertions enabled. It checks the layer table, all nine deletions
at the boundaries, and the height conditions directly for k = 6,7.
It compares the binary and ternary split recurrences and direct
binary rank on all 511 nonempty selections of the nine boundaries
in each of the 24, 264 and 336 state machines. H_2 reaches full
rank on 495, 510 and 510 selections respectively. H_3 reaches it
on all 511 in each machine. These numbers concern numerical ranks.

For the 264-state example and boundaries 1,4,5,8,9 the rational
binary bound is 13, while H_3 = R = 14. The root split into
{0,2}, {1}, {3} on the four output states supplies ten dimensions
and splitting {0,2} adds four. The checker uses exact fractions
for this claim. Here the binary bound already exceeded five.

The general proofs are on paper with finite checks and no proof
assistant formalization. The question of universal simultaneous
representatives for the enlarged spaces remains open here.
