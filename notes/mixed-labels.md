# Sharing the cost of a position between forest labels

Use a shortest reset word of a complete synchronizing automaton and a
selection I of internal positions. As in the [maximum-height bound](top-height.md),
write S_i for the prefix image, T_i for the remaining suffix map,
t_i for its image size, B_i for its fibre functions modulo constants,
and W_i = B_i + B_(i+1). Work over the rationals. The height r_i is
dim W_i. Write F for the [forest score](forest-layers.md) and R for
the dimension of the sum of all output differences on S_i tensored
with W_i over i in I.

Call a three-dimensional W a four-block space if it consists of all
functions constant on the blocks of a four-block partition, modulo
constants. For W_i this is equivalent to the pairs
(T_i(x),T_(i+1)(x)) taking exactly four different values as x varies.
Indeed the common level sets of the functions in W_i are precisely
these classes, and four classes give equality by dimension.

**Theorem.** Suppose all selected heights are two or three and
R = F < |I|. In every maximum forest there is a four-block label W
on between one and three edges such that at least four distinct
selected positions i with t_i = 2 have W_i contained in W.

Here the forest uses the cliques on S_i with edge weight r_i and
retains the source space as label. The condition t_i = 2 allows
one transition position of height three. The theorem strengthens
the earlier numerical restriction by forcing several positions
inside the same space.

**Sufficient test.** Suppose a layer packing leaves at most one
position unmatched. If no height-three four-block source space in
the selection contains W_i from four positions with t_i = 2, then
the enlarged spaces admit simultaneous independent rank-one
representatives. Indeed every subcollection inherits a packing
missing at most one. A dimension failure would force R = F = |I|−1
on that subcollection, contradicting the theorem. Apply
[Rado's theorem](shortest-cuts.md). This covers arbitrary numbers
of positions and includes mixtures without any four-block label.
It does not include position zero.

## Local counting

The suffix sizes are nondecreasing. At internal positions t_i ≥ 2
and r_i ≥ t_i by deletion of the next letter. Let k be the last
internal position with t_k = 2, if it exists. Temporarily omit k
from the count even if selected, keeping the original forest.
All remaining positions with t_i = 2 have height two since
t_(i+1) = 2. All others have t_i = r_i = 3.

Fix a label W and consider positions with W_i contained in W.
The two-block suffix indicators are normalized to vanish at a
common reference state. They are nonzero and distinct, since
T_j separates S_i for j > i. Every counted position with t_i = 2
supplies two such indicators, at i and i+1. A list of L such
positions therefore uses at least L+1 distinct indicators when
nonempty. Equality requires consecutive positions.

* In dimension two there are at most three nonzero normalized
  indicators, by restriction to two pivot coordinates. Thus L ≤ 2.
* In a four-block space there are at most seven, giving L ≤ 6.
  There are at most six positions with t_i = 3 by the
  [four-coordinate count](top-height.md). More strongly, at most
  ten positions of either type combined can be contained in W,
  even including k. Project S_i to the four blocks. Its projection
  is proper because T_i is nonconstant globally but constant there.
  It meets at least two blocks since T_(i+1) separates it. No two
  projections coincide by deletion. There are ten possible subsets.
* For any other label of dimension three there are at most five
  nonzero normalized indicators and at most two positions with
  t_i = 3. In particular L ≤ 4.

To prove the last claim, lift W by adding constants and take four
pivot states. Some other state evaluates a function by a linear
combination of its pivot values whose coefficients sum to one
and are not a unit vector. Otherwise W would be a four-block
space. Fix the bits at two pivots leaving two nonzero coefficients
free. At most three of the four choices for the remaining bits can
give value zero or one. Indeed if all four did, the two nonzero
increments from the same starting bit would have the same sign
and magnitude one, making the double increment impossible.
Thus at most twelve binary functions occur, including constants.
Pairing complements leaves at most five nonconstant normalized ones.

A three-block partition on the pivots merges one pair. The two
unmerged coefficients and the merged sum must be a unit vector,
by evaluating the three block indicators at the extra state.
Two nonbinary coefficients force the merged pair, and more than
two are impossible. With exactly one nonbinary coefficient the
other three contain at least two ones since the total is one.
Exactly two ones allow two choices of partner, and three allow
none. The pivot partition determines the original partition,
proving the bound of two.

## Counting each position once

Assume R = F. In the output basis of forest differences the full
matrix span is then exactly the direct sum of the edge spaces,
by the [fundamental cut argument](split-rank.md). Hence W_i is
contained in every edge label on the minimal subtree joining S_i.
Assign one unit for i divided equally between the **distinct labels**
of this subtree, independent of the number of edges with each label.

For a label W on e edges, among positions assigning it a share
after omitting k let H count those with t_i = 3, L those with
t_i = 2, and U those among L using only this label. The H positions
can only use W, since there is no larger dimension available.
The total charged to W is therefore at most

    H + U + (L−U)/2.                                         (1)

The H+U images lie individually in components of the e-edge
subforest labelled W. They are distinct by deletion, so

    H+U ≤ 2^(e+1)−e−2,      H ≤ binom(e+1,2).                (2)

For the first inequality count subsets of size at least two within
each component and combine the bounds using superadditivity in
the edge count. For the second use the distinct pairs from the
[maximum-height argument](top-height.md). In particular e = 1
allows only one unshared position and e = 2 allows at most four.

Suppose the asserted four-block label does not exist. Compare (1)
to the forest contribution e dim W.

* For dimension two, H = 0 and L ≤ 2. Even at e = 1 we have U ≤ 1,
  so the charge is strictly smaller than the contribution.
* For dimension three outside the four-block case, H ≤ 2 and L ≤ 4.
  At e ≥ 2 the charge is strictly below 3e: equality at e = 2
  would require all six positions unshared, violating (2).
  At e = 1 the charge is at most three, with equality only for
  H = 1, L = 4, U = 0.
* For a four-block label, e ≥ 4 gives strict inequality by the
  ten-position bound. For e ≤ 3 our assumption gives L ≤ 3 even
  counting k. At e = 1,2 the bound (1) is strictly below 3e by
  (2). At e = 3 equality requires H = 6 and L = U = 3. Such a
  label receives no shared positions and cannot be used by k,
  since that would give a fourth two-block position.

Since |I| > F, k must have been selected and every label must attain
equality after its omission. At least one label must be of the
one-edge non-four-block type, as k must use some edge. Take the
earliest remaining two-block position sharing such a label. Its
charge must be shared with exactly one more label of the same type,
by equality in (1) and the exclusion of sharing in the other case.
Each label has four such positions. For each label these must be
consecutive, since only five indicators are available. Both lists
start at the chosen earliest position, so coincide. Four distinct
nonzero normalized binary indicators span at least three dimensions.
The two labels must therefore be the same space, a contradiction.

## Checks and limits

Run [check-mixed-labels.py](check-mixed-labels.py) with Python 3.10+
and assertions enabled. The script checks the local charge arithmetic
through eight edges (the displayed constant bounds suffice beyond
that), illustrates the pivot argument on integer coefficient samples,
and checks the local space counts by rational elimination. The pivot
proof above applies to all rational coefficients.

For unordered pairs of distinct labelled maps on 2,3,4 states the
checker examines all 37,260 shortest words. The 41,928 height-three
positions are all four-block, as expected with at most four states.
On the [decoder examples](layer-obstruction.md) with 24,264,336 states,
the counts of height-three positions of the two types (four-block,
other) are respectively (2,3), (1,5), (1,5). The theorem is a paper
proof without proof assistant formalization. It leaves open the
four-block case, larger residual gains R−F and higher dimensions.
No general reset threshold bound is claimed.
