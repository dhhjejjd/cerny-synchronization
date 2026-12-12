# Repetition forced by a nine-cut obstruction

Consider any nine internal cuts of a shortest reset word, with no
spacing hypothesis. Call them deficient if their full rational cut
spaces have joint dimension less than nine. By the [eight-cut
theorem](eight-cuts.md) and Rado's theorem this is equivalent to
failure to find independent rank-one representatives for these cuts.

Write u_1,...,u_8 for the nonempty factors between consecutive
selected cuts. The prefix before the first cut and suffix after the
last are not in this list.

**Computer-assisted theorem.** If the cuts are deficient, then

* on any shortest word, two factors u_i,u_j with j >= i+2 have
  equal length,
* on the lexicographically first shortest word for any fixed total
  alphabet order, two such factors are identical as words.

Thus, for example, a selection with eight distinct gaps always passes,
regardless of the earliest cut or the ratios of the gaps. On a unique
shortest word, failure requires a literal repetition. These conclusions apply in
arbitrary state and alphabet sizes.

There is a more specific restriction. By the [four-state
classification](nine-spacing.md), a deficient selection starts with
`a` three-state images and ends with `9-a` two-state images, where `a` is 3
or 4. Throughout the following statements compare lengths in the
first version and words in the lexicographic version.

1. For a=3 there are at most five distinct values among the eight
   factors. For a=4 there are at most seven.
2. Some factor between triples has the same value as a factor
   between pairs, with one possible exception. Neither factor in
   this comparison is the transition from a triple to a pair.
   The exception requires a=4, the following image sequence up to
   relabeling, and suffix ranks 2,2,2,2,3,3,3,3,3.

       123, 023, 013, 012, 03, 02, 13, 23, 12

   It also requires a state outside the four displayed states in
   both exterior sets of the third and fourth selected cuts.
   The nonadjacent repetition theorem still holds in this case.
   Realizability of this exception is not asserted.

## Comparing replacement words

For a shortest word use the preorder by length. For the lexicographically
first shortest word use length first, then lexicographic order.
In either case, if replacing an interval by a word v still resets,
the original interval is at most v in the chosen comparison. In the
second case this follows by removing the unchanged common prefix
when lengths are equal. In particular, every proper nonempty factor
of a replaceable interval is strictly smaller than v.

Use zero-based indices in the rest of the proof and the code.
Let S_i and T_i be the prefix image and suffix map at cut i, for
0 <= i <= 8. Set S_(-1)=Q at the beginning of the word.
For the factor from i to j let f denote its transformation. It
takes S_i onto S_j. The partition given by T_j after f is that of
T_i. Whenever T_l is constant on f(S_k), the factor from i to j
can replace the interval from k to l.

We use the masks from the [preceding proof](nine-spacing.md).
There are four named states V, identified with singleton masks.
Every other state has an empty mask, a singleton or at most one
specified kind of doubleton. The suffix partition of each selected
cut is known on every mask, and each of its blocks meets V.

For each i,j tested, enumerate the possible masks of the four
images f(x), x in V. On S_i require actual images in S_j covering
it. Check equality of the two partitions on V. This leaves the
following necessary comparisons.

* For every l, inspect k=0,...,l-1. If the masks of f(S_k) are
  constant under T_l, record the interval from k to l. It suffices
  to record the first such k since shorter intervals with the same
  end are its proper factors.
* For k=-1, f(Q) can only have masks in the T_j blocks hit by f(V).
  Indeed T_i has every block represented on V. If T_l is constant
  on this possibly enlarged mask list, record the interval from
  the beginning to l as well.

This uses only necessary constraints. We allow different factors to
have unrelated transformations even when they compare equal.

## Enumerating ordered equality classes

Apply the comparisons first to each of the eight individual factors.
For every candidate action record two sets of factor indices.
An interval comprising just one of the eight factors gives a weak
comparison. For a longer interval, each contained factor gives a
strict comparison. An interval from the beginning has a nonempty
initial prefix, so every listed factor it contains is strictly smaller.
The interval ending at cut zero from the beginning gives no such index.

The dynamic program starts with the empty set X. Think of X as the
indices already assigned smaller values. Add a nonempty set Y of
unused indices as the next equality class. For each i in Y require
at least one candidate for i whose strict indices lie in X and
whose weak indices lie in X union Y. Every real obstruction gives
such a path from the empty set to all eight indices. Comparisons
of lengths may allow additional paths because sums have been relaxed.

At each set retain three statistics independently. They are the
maximum number of classes, whether a path exists on which each
class has index diameter at most one, and whether a path exists
on which no class contains both an index below a-1 and an index
at least a. The latter two flags are existential and need not use
the same path. The transition depends only on X and Y.

| triples | input patterns | no path | maximum class count on surviving patterns (count) | diameter at most one throughout | no mixed class |
|---|---:|---:|---|---:|---:|
| 3 | 3696 | 3668 | 3 (5), 4 (20), 5 (3) | 0 | 2 |
| 4 | 2304 | 1961 | 2 (1), 3 (6), 4 (41), 5 (120), 6 (135), 7 (40) | 0 | 1 |

The zero column proves the nonadjacent repetition assertion.
The maximum counts prove the bounds on distinct values.

## The three remaining patterns without a mixed class

In the three-triple case the two patterns begin with 023,013,012
and have pair orders

    23, 13, 03, 02, 12, 01
    23, 13, 03, 12, 01, 02.

The first six suffixes have rank two. Neither pattern has an
exceptional pair in the terminology of the preceding note.
For each, restore exact length inequalities. Use positive strictly
increasing real positions t_0,...,t_8 and t_(-1)=0. For each adjacent
interval and also for (4,6), require the disjunction over its
candidates of the conjunction of

    t_j - t_i >= t_l - t_k

for all recorded replacements (k,l). Both systems are unsatisfiable.
This excludes both patterns even without imposing any condition on
equalities among the factors.

For the four-triple exception displayed above, the length relaxation
is satisfiable. Its missing pair is 01. The only possible doubleton
mask is therefore {2,3}. Disallowing this mask and rerunning the
dynamic program rules out paths without a mixed class. Thus the
overlap stated in the theorem is necessary.

## Reproduction and limits

Run [the check](check-nine-repetition.py) using
`python notes/check-nine-repetition.py` from the repository root,
with Python 3, assertions enabled and the `z3-solver` package.
The finite enumeration reuses the previous classification. Only
the additional length checks on the final three patterns use Z3
(tested with 5.5.0). No independent solver proof certificate or
proof-assistant formalization is provided.

This result gives necessary conditions for failure. A repeated
factor need not cause a rank defect. The checks do not decide
whether any nine-cut obstruction occurs on a shortest word, nor
do they settle the general Cerny conjecture.
