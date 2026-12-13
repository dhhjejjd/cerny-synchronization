# Repeated two-block windows in dimension four

Fix a shortest reset word. Write T_i for the suffix after i letters
and S_i for the corresponding prefix image. For every suffix with
two image states let f_i indicate the fibre avoiding a fixed reference
state. Work over the rationals modulo constants. The f_i are distinct,
since for j > i the suffix T_j separates S_i while T_i collapses it.

Call i a window start when f_i, f_(i+1), f_(i+2) exist and span a
plane. Count a set of starts at least two apart, so the pairs of
positions (i,i+1) used as witnesses are disjoint. Their three-time
windows may share an endpoint. Changing the reference state can
negate a normalized function modulo constants but preserves spans.

**Computer-assisted theorem.** In any four-dimensional function space
E there are at most four such windows with planes contained in E.
If there are four, E consists of the functions on a five-block
partition modulo constants. Exactly one consecutive pair of starts
differs by two. The other two gaps are at least three.

This bounds the number of distinct doubled planes incident to a
four-dimensional label in the sense of the [path lemma](double-links.md),
when the two witnesses for each plane are disjoint from those for
other planes. In particular it applies to doubled links whose endpoint
spaces intersect in exactly a plane. If their intersection is larger,
two witnesses need not define a window and this theorem does not
count them.

**Consequence.** Four windows starting at i,i+2,i+4,i+6 span exactly
five dimensions. The upper bound is two for the first plane and one
more per subsequent plane by the shared endpoint. A span of at most
three is impossible by the three-dimensional path argument: the first
and third planes would intersect in a line giving a repeated binary
partition at disjoint times. A span of four is excluded by the theorem.

## Reducing arbitrary state counts to a finite list

A plane here contains precisely three nonzero normalized binary
functions. Indeed two pivot coordinates admit at most three nonzero
patterns. If all occur, the pattern 11 is the sum of 10 and 01
throughout the state set. Thus the plane is the full function space
on three blocks modulo constants. This is the argument from the
earlier path lemma. In particular different starts in our selection
give distinct planes.

Suppose there are at least four windows. They require at least nine
distinct nonzero binary functions in E, even allowing all possible
endpoint overlaps. Lift E by adding constants and choose five pivot
states determining every function in the lift. Normalize at pivot
zero. There are sixteen possible four-bit patterns including zero,
and at least ten are realized by binary functions.

Every other state's evaluation is a linear combination of the five
pivot values with coefficients summing to one. To bound each
coefficient, normalize at a different pivot. The number of available
binary functions is unchanged, by complementing indicators as needed.
More than half of the four-cube is available. In the direction of
the coefficient being tested at least one of the eight parallel
edges therefore has both ends available. Evaluating their difference
shows that coefficient is 0, 1 or −1. Up to reordering, the only
possibilities besides unit vectors are

    (1,1,−1,0,0)     and     (1,1,1,−1,−1).

Return to the first normalization. Each of the forty possible extra
rows imposes a mask on the sixteen patterns, retaining just those
that evaluate to zero or one. Intersect the masks in all possible
subfamilies, discarding intersections of size below ten as they
arise. For each surviving mask include **every** extra row compatible
with all its patterns. This may add states. It retains all actual
evaluation rows up to duplicates and does not change the binary
functions on the pivots. Linear identities persist because values
are determined by the pivots. Requiring a side to meet other sets
can only become easier with the added states.

## Chronological test

Enumerate ordered triples of distinct nonzero indicators in which
one is the disjoint union of the other two. Build from right to
left. Only the last indicator of a prepended triple may be reused,
and then only as the first indicator of the current list.
For each newly inserted indicator a require one of its two sides
to meet both sides of every later indicator. This is necessary:
the side containing the actual S_i works, by deletion of the
interval from i to any later selected time.

The recursion remembers the set of later indicators and the first
one, and returns all possible pairs (additional windows, additional
endpoint overlaps). It need not check the letters of the word.
Ignoring other transition constraints enlarges the search, so a
surviving schedule alone is not a realizability proof.

| distinct rows after completion | nonzero indicators | maximum windows in test | masks |
|---:|---:|---:|---:|
| 5 | 15 | 4 | 1 |
| 6 | 11 | 3 | 30 |
| 6 | 9 | 3 | 10 |
| 7 | 9 | 2 | 30 |
| 7 | 9 | 3 | 120 |

Only the unrestricted mask on five pivot rows permits four windows,
and there the overlap count is always one. In that case every
original state evaluates as a pivot, so the five pivot classes
give the asserted partition. This proves the theorem.

Run [the finite proof](check-four-dimensional-windows.py) with
Python 3.10 or newer and assertions enabled. The reduction is on
paper and the enumeration uses integer masks, without a proof
assistant. The argument does not rule out branching at dimension
four, handle general higher-dimensional intersections, or control
the full forest packing deficit. The general reset bound remains
open here.
