# The terminal four-block space and cycles of distinct planes

Consider internal positions I of a shortest reset word, of heights
two and three. As in [the link graph](double-links.md), write S_i
for the prefix image, T_i for the suffix map, t_i for its image size,
B_i for its fibre functions modulo constants, W_i = B_i + B_(i+1),
and r_i = dim W_i. Work over the rationals. Let k be the last internal
position of suffix size two in the whole word, if any.

The graph G has the distinct selected three-dimensional W_i as vertices.
Join U and V if a selected position i with t_i = 2 and i different
from k satisfies W_i contained in both. Color this edge by the
plane U intersect V, necessarily W_i. Several edges may have the
same color.

**Theorem.** Suppose the [forest-layer packing](forest-layers.md)
misses at most one position. If every cycle of G has a repeated
color, then the enlarged cut spaces admit simultaneous independent
rank-one representatives. This includes every forest, with no
restriction on how many prefix images concentrate on four states.

More precisely, a failure under the packing hypothesis forces at
least one of the following.

1. A subgraph with all edge colors distinct has a component with at
   least two independent cycles.
2. A vertex W contains W_i for ten selected positions, the word has
   a first suffix of size four, and W is the function space of that
   suffix. Position k is selected with W_k not contained in W.
   Even after deleting W from G, some cycle has all colors distinct.

The proof permits arbitrary overlap of the selected prefix images.
These necessary alternatives are not examples of actual failures.

## At most one label can reach ten

By the [mixed-label bounds](mixed-labels.md), a three-dimensional
label W contains W_i for at most ten positions. To reach ten it must
be the function space of a four-block partition. On its four blocks
the ten projected images must exhaust the six pairs and four triples.
Indeed T_i and T_(i+1) factor through these blocks, the former
collapsing S_i and the latter separating it. Thus the projected
images are proper, have size at least two and are distinct by
interval deletion.

Take the last such position j. The suffix T_(j+1) separates every
one of the ten images, since otherwise deleting from just after
that image through j gives a shorter reset. It factors through the
four blocks and separates all six pairs of blocks, so t_(j+1) = 4
and B_(j+1) = W. Since t_j ≤ r_j ≤ 3 and suffix sizes never decrease,
this is the first suffix of size four. This proves uniqueness, even
when position j+1 is the end of the word.

## Reduction to a minimal failure

Assume a counterexample and take a minimal failing subcollection J.
Let m = |J|, R its enlarged joint dimension and F its layer score.
By restriction of the packing, m−1 ≤ F ≤ R < m. Thus R = F = m−1.

Use a maximum forest with edges labelled by their source spaces.
The [fundamental cut argument](split-rank.md) identifies the full
matrix span with the direct sum of the edge spaces in forest
coordinates. Every W_i is contained in every label along the
minimal subtree joining S_i. Say i uses these edges.

If a label U occurs on e edges, **at least e dim U + 1 positions
use some edge of that label**. Project onto its e coordinates.
The image has dimension e dim U. If p positions use the label,
the remaining m−p positions give at least m−p dimensions in the
kernel by minimality. This proves the claim. Therefore a
three-dimensional label occurs at most three times. If it occurs
three times it must be the unique label W reaching ten above.
Call it exceptional only when it actually has three edges.

There is at most one edge of height two. Indeed each gives a
fundamental split of crossing rank two, and the
[two-dimensional split lemma](two-dimensional-cuts.md) permits at
most one in a minimal failure. The support is connected, so distinct
tree edges give distinct splits. If present this edge is used by
exactly three positions ending at k, all with the same plane.

## Counting the shared positions

First set aside k if present. Count all remaining positions using
a height-two edge against its two dimensions. If the exceptional
label is present, count all remaining positions using it against
ten units, one more than its nine forest dimensions. Write epsilon
for this extra allowance, zero when there is no exceptional label.
If k belongs to J with W_k contained in the exceptional label, we
can also set epsilon to zero: at most nine of the ten remain.

There are N other three-dimensional labels. Each occurs on e = 1
or 2 edges. For each such label at most 3e−2 positions can use
that label alone. Indeed their distinct images must lie in individual
components of its own e-edge subforest. One edge allows just one
pair, and two edges allow at most four images of size at least two.

Every still uncounted position has a plane shared by at least two
of the N labels. For each **distinct** such plane choose just one
pair of those labels containing it, and assign every remaining
position with this plane to that same link. Its two endpoints
need not occur on each assigned subtree: here only containment
matters, since we already counted the unshared positions. Distinct
planes cannot choose the same pair. We obtain a subgraph with all
colors distinct. Say it has l links and d links used twice.

By the [path lemma](double-links.md) no link is used more than
twice and the doubled links form disjoint paths. Thus d ≤ N−1
for N positive. Writing z = 1 if k belongs to J and zero otherwise,

    F + 1 = m ≤ F − 2N + epsilon + l + d + z.

Consequently l ≥ N+2−epsilon−z. If l ≥ N+1, some component has
at least two independent cycles. Otherwise l = N, epsilon = z = 1
and a cycle remains on the ordinary labels alone. This proves the
two alternatives when N is positive.

## The case of no ordinary label

If there is no exceptional label either, the height-two edge alone
cannot support three distinct prefix images. An exceptional label
alone is also impossible: its three edges support at most four
states in one component, hence at most nine selected positions by
the [eleven-position result](eleven-slots.md) and dimension nine.
A disconnected three-edge forest supports at most five images
within components.

It remains to have the exceptional label and one height-two edge.
Here F = 11 and m = 12. Ten positions use the exceptional label,
and three use the height-two edge. The lists must overlap. All
three positions on the latter list have the same plane, which
therefore lies in the exceptional label. All twelve positions
would then have their spaces W_i contained in that label, exceeding
ten. This closes the proof by Rado's theorem.

## Checks and limits

Run [check-terminal-label.py](check-terminal-label.py) with Python
3.10+ and assertions enabled. It checks the local separation condition
on all partitions of four blocks and the numerical implication of
the link count for N through 50. On the earlier seed-732 sample it
also builds G using all internal positions of height two or three.
The last two columns count words, including graphs with isolated
vertices.

| states | sampled words | at least one link | a cycle |
|---|---:|---:|---:|
| 6 | 2766 | 187 | 1 |
| 7 | 3090 | 100 | 1 |
| 8 | 3430 | 101 | 0 |
| 9 | 3574 | 71 | 0 |
| 10 | 3664 | 53 | 0 |

In both cyclic cases there were three edges and one color. No
ten-position label occurred. The graph sample is not a test of the
packing hypothesis. The script also checks the local counts on the
classical words for n = 3 through 14.

The argument is on paper and uses earlier computer-assisted results.
It has no proof assistant formalization. Arbitrary heights and larger
packing losses remain outside this theorem. Even for the enlarged
spaces, proving simultaneous representatives on some shortest word
of every automaton is still open here.
