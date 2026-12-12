# A forced conflict for graph path certificates

Consider the following sufficient test from [path matrices on graphs](graph-basis.md).
Choose a connected simple unweighted auxiliary graph on Q. For each
unordered pair x,y take a shortest path with vertex set P_xy and form

    R_xy = (e_x − e_y) 1_(Q minus P_xy)^t.

Complete this list to a rational basis using elementary matrices
E(x,y,z) = (e_x − e_y) δ_z with z distinct from x,y. Match all
internal cuts of a shortest reset word to distinct available basis
elements. Availability means membership in the [cut space](shortest-cuts.md).

**Result.** For every n ≥ 5 there is a strongly connected two-letter
automaton with a unique shortest reset word for which this test fails
for every graph and every tie choice. The same conflict excludes the
growing construction in the preceding note and the branching-tree
construction. It does not disprove the general cut criterion or the
Černý conjecture. We give a different completion for the whole family.

## The five-state conflict

Use image lists on states 0 through 4, in left-to-right word order,

    a = (0,2,4,1,3),    b = (4,3,0,4,3).

The unique shortest reset is bbaabb. Here is a short verification.
The new images first reached at each distance, stopping at the first
singleton level, are listed below. Strings of digits denote sets.

| distance | new images |
|---|---|
| 0 | 01234 |
| 1 | 034 |
| 2 | 013, 34 |
| 3 | 012, 13 |
| 4 | 024, 12 |
| 5 | 24, 03 |
| 6 | 01, 4 |

Following incoming transitions from the preceding level, the singleton
4 has the unique shortest chain 01234, 034, 34, 13, 12, 03, 4 with
the stated letters. Write S_i for the prefix image and B_i for the
remaining suffix fibre containing S_i.

| cut | S_i | B_i | only exterior fibre |
|---|---|---|---|
| 2 | 34 | 134 | 02 |
| 3 | 13 | 123 | 04 |
| 4 | 12 | 124 | 03 |

Each of these cut spaces is one-dimensional. Its output difference
is forced by the two-state image. Its unique exterior fibre supplies
the input indicator, with support of size two. An E cannot serve.
The [zero-diagonal lift](forest-cuts.md) is injective, so passing to
sum-zero inputs cannot disguise a different support. The only possible
R therefore has the displayed pair as endpoints and exactly B_i as
path vertex set, even allowing a nonzero scalar factor.

Cut 2 forces the path 3–1–4, requiring the edge 13. Cut 3 forces the
path 1–2–3, forbidding that same edge. Two cuts suffice. In fact the
argument applies to any path family using the one-edge route on every
graph edge and only elementary matrices as extras.

## Arbitrarily many states

Replace 0 by the set C={0,5,...,n−1}, retaining 1 through 4. Let a
cycle C in the listed order and act as before elsewhere. Let b send
C to 4 and keep its old values elsewhere, in particular b(2)=0.
The two a-cycles communicate via b, proving strong connectivity.

Collapsing C to 0 gives the five-state quotient, so no shorter word
can reset and the only candidate at length six is bbaabb. Its first
b gives exactly 034 and the rest follows the old chain. The three
displayed B_i remain unchanged. The unique exterior fibres now contain
all of C in place of 0. Indeed the suffixes begin with zero or more
copies of a followed by b, so each treats all of C identically.
The same forced conflict persists.

## A completion without a graph

The direct-edge requirement can be dropped. The following lemma
gives one sufficient replacement. Assign a proper set D_xy containing
x,y to each unordered pair, and take the corresponding R with D
instead of P. Suppose there is a state o with

* D_ox={o,x} for all x distinct from o, and o belongs to no other D,
* for each x the other states can be ordered so that D_xy minus x
  contains y and only states up to y in this order.

Then all these R are independent over the rationals. Indeed write
a_xy = −a_yx for signed relation coefficients and c_x for their row
sum. The equation in row x at column z distinct from x reads

    sum_(y with z in D_xy) a_xy = c_x.

At o it yields a_oz=c_o for every z other than o, so (n−2)c_o=0.
Thus all coefficients through o vanish. Evaluating each remaining row
at o gives c_x=0. The local incidence matrix on the other states is
unit triangular, hence all row coefficients vanish.

For the example take the three displayed B_i as D on their respective
pairs, and D_xy={x,y} elsewhere. One can take o=0. For each local order
list the ordinary pairs first, then 12,13,34, ignoring nonincident
pairs. The extra member of each exceptional set occurs earlier at
either endpoint. The sets need not be consistent paths.

One can retain this **entire** list of R and also include E(0,4,2)
for cut 1 and E(0,3,2) for cut 5. Both are available since 2 is a
singleton exterior fibre at those cuts. At n=5 the ten R and two E
have binary rank twelve, verified in the checker, hence rational rank
twelve. For n>5 any relation has zero coefficients through each new
state by the same row calculation as at o, since neither E uses a
new output row. Restriction to the original five rows and columns
then gives the verified five-state relation problem. This proves
independence. As the elementary matrices span the whole lifted space,
the list extends to a rational basis by adjoining more E. All five
cuts are now matched in that basis.

## Smallest size in the binary test

For n=3 the triangle works. Internal images have size two, are distinct
by interval deletion, and their complementary singletons give the three
available pair matrices. For n=4 the finite check below covers every
unordered pair of distinct labelled transformations and every shortest
reset word. A repeated letter in a synchronizing automaton at these sizes
can be handled by adding the identity as a distinct second transformation.
This leaves the shortest image trajectories unchanged.

Consequently five is the smallest failure size among binary automata
with n ≥ 3 for the stated shortest-path test. The n=4 assertion is
computer-assisted. It does not assert minimality for larger alphabets.

## Reproduction and limits

Run [the checker](check-route-obstruction.py) with
`python notes/check-route-obstruction.py` beside the previous helpers.
It enumerates the four-state connected nonpath graphs, shortest-path
tie choices, and all possible two-element elementary completions.
After exact determinant checks and deduplication it finds 984 bases
up to the fixed orientation convention. All 36,900 shortest words
from the four-state binary enumeration match a basis. At five states
the program independently checks all 728 connected labelled graphs
against the forced paths. It verifies strong connectivity, the unique
shortest word and the repaired lists for n=5 through 20.

The infinite-family arguments are paper proofs with the stated finite
checks, without proof-assistant formalization. No priority claim is
made. The obstruction concerns a prescribed kind of basis completion.
The unrestricted independent-representative question remains open here.
