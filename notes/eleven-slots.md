# One extra suffix and eleven local representatives

Let a shortest reset word have length L in a complete automaton on
n states. Use the rational sum-zero space V, prefix images S_i,
prefix operators P_i and remaining suffix operators T_i from the
[original question](shortest-cuts.md). Write U_i = im P_i,
B_i = row T_i and A_i = U_i ⊗ B_i. The original test fails even on
[unique shortest binary words](delay-obstruction.md).

**Theorem.** On any ten internal cuts the sum of the A_i has
dimension at least nine. On any eleven it has dimension at least ten.
Consequently for the enlarged spaces

    C_i = U_i ⊗ (B_i + B_(i+1)),    1 ≤ i < L,

any selection of at most eleven internal positions admits independent
rank-one representatives. For n ≥ 9 this also holds when the selection
may include position zero, with C_0 = V ⊗ B_1.

These are local statements for arbitrary alphabet size. A simultaneous
choice for all L positions would imply L ≤ (n−1)². A [binary counterexample](rotation-obstruction.md)
rules out this global choice in general. The restriction n ≥ 9 in the
last assertion is a sufficient condition.

## Why ten cannot have rank eight

Use the [eight-cut theorem](eight-cuts.md) and the
[nine-cut classification](nine-spacing.md), both computer-assisted.
Suppose ten cuts span only eight dimensions. Every nine then have
rank eight and use four states in their prefix images. Two such
selections share eight distinct images of size at least two. On three
states there are only four such subsets, so the supports coincide.
Every image is a triple or a pair by the classification. Hence we
have all four triples followed by all six pairs on a set D of size four.

For x in D let g_x indicate the exterior of the triple missing x.
Here the exterior means the complement of the suffix fibre containing
the prefix image. Apply the classification to the four triples and
any five pairs. Each g_x restricts to the unit indicator of x on D.
At each pair the exterior indicator is the sum of the two g_x for
the complementary labels. These functions are fixed by the triples,
so taking all six pairs shows that their supports are pairwise
disjoint on the whole automaton. Each state thus has one label or
none. The central suffix fibre at a pair contains every state with
either endpoint label and every unlabelled state.

Take the factor F from the last selected triple to the first selected
pair. It maps two members u,v of that triple to the same endpoint p.
Let d be the omitted state of this last triple. The triple {u,v,d}
occurred strictly earlier. Choose a selected pair containing p and
the label of F(d), using any other endpoint if the label is p or
absent. Its suffix is constant on F({u,v,d}). Thus F replaces the
interval from the earlier triple to that pair, which strictly contains
the original occurrence of F. This contradicts shortestness.

In particular two deficient selections of nine cannot share eight
cuts. Their shared eight already span dimension eight, so their union
would also have rank eight.

## Eleven cuts

Let D now be the union of eleven selected images, with v states.
Suppose the joint rank is at most nine. For a state x let d count
the selected images containing x. Projection onto output row x
adds at least b(d) = ceil(log2(d+1)) dimensions to the contribution
from images avoiding x. Indeed the d exterior indicators are distinct
nonzero binary vectors vanishing at x, by interval deletion. They
remain faithful modulo constants, and a rank r space has at most
2^r binary vectors by projection onto pivot coordinates.

For d = 1,2,3,4 the other cuts contribute at least 9,8,8,7
respectively by the ten-cut bound and the eight-cut theorem. Adding
1,2,2,3 rules out every case. Thus every state occurs at least five
times. The [weighted row inequality](row-slots.md) gives at least
3v/2 dimensions from level two alone. Some image has size at least
three, since [pairs alone](separated-pairs.md) admit independent
representatives. Level three therefore adds a strictly positive
amount, forcing v ≤ 5.

If v = 4, all eleven subsets of size at least two occur. The full
four-set comes first. Its nonzero exterior indicator vanishes on D
and supplies three independent output differences. Each of the four
triples has exterior meeting D by deletion from the full set. On D
these indicators are the four unit vectors, supplying another eight
dimensions by restriction to the columns of D in the
[zero-diagonal lift](forest-cuts.md). Smaller v cannot fit eleven images.

If v = 5, some pair occurs together in at least two images since
eleven images contain at least eleven pair incidences. Order its
endpoints first, then the remaining states arbitrarily. At each row
use images containing that state and an earlier partner. The numbers
of eligible images at positions two through five are at least
2,2,4,5. Indeed at position j at most 2^(5−j)−1 incident images
can avoid all earlier partners. Taking differences against earlier
partners yields a triangular rank bound by the last nonzero row,
as in the [ordered row argument](eight-cuts.md). Applying b gives
2+2+3+3 = 10, again impossible.

## Recovering a dimension

Every ordinary A_i has trace zero. Deleting letter i+1 fails to
reset, so T_(i+1) P_i is nonzero. Thus some covector in B_(i+1)
is nonzero on some vector in U_i. Their tensor has nonzero trace.
For every nonempty internal selection the enlarged span therefore
gains at least one dimension over the ordinary span. The bounds above
and the eight-cut theorem give the dimension inequalities through
eleven. Apply [Rado's theorem](shortest-cuts.md) to rank-one bases.

If position zero is included, B_1 is nonzero by shortestness.
With at most eight other positions their ordinary dimensions plus
one trace direction suffice (position zero alone is immediate).
With nine or ten others the same proof works unless their ordinary
rank is respectively eight or nine. In the former case their support
has size four. In the latter case a state of degree one leaves nine
cuts of rank at most eight on four states, so the support has size
at most five. Degree two is impossible since 8+2 exceeds nine.
If all degrees are at least three, level two gives at least v and
level three contributes positively as before, so v ≤ 8. For n ≥ 9
there is always a state outside the support in these exceptional
cases. All enlarged internal spaces vanish in that output row,
whereas C_0 has a nonzero projection there. This gives the last
required dimension.

## Checks and scope

Run the earlier check-eight-cuts.py and check-nine-spacing.py in
notes, then [check-eleven-slots.py](check-eleven-slots.py) with
Python 3.10+ and assertions enabled. The new script checks all
11,520 labelled replacement cases after fixing the last triple,
including arbitrary exterior splits, and the row-bound arithmetic.
It also computes exact ranks on the nine designated boundaries of
the timer and binary examples. The ranks increase from 8 to 30 and
from 8 to 23 respectively. These examples only illustrate the gain.
The proof beyond the cited finite classification is by hand and has
not been formalized in a proof assistant.
