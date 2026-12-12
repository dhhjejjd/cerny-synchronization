# Four-state support and a spacing theorem for nine cuts

Use the [cut spaces](shortest-cuts.md) of a shortest reset word in a
complete automaton. The number of states and alphabet size are arbitrary.

**Computer-assisted theorem.** Select nine internal cuts at positions
t_1 < ... < t_9, counting letters from the beginning. Let G be the
largest of their eight successive gaps. If

    t_1 > G,     t_(i+2) - t_i > G for i=1,...,7,

the nine cuts admit simultaneous independent rank-one representatives
over the rationals. This includes any nine consecutive internal cuts
starting at position two or later. More generally, nine equally spaced
cuts of step d work whenever the first position exceeds d.

There is also a restriction without any spacing condition. A deficient
nine-cut family must have one of just two patterns of prefix images
on a total of four states. We describe its suffix functions on the
entire automaton below. This part uses only minimality under deletion
of a contiguous interval.

## Reducing the image families

Write S_i for the image at selected cut i, T_i for the remaining
suffix, and E_i for the complement of its fibre containing S_i.
A fibre outside that central one is called exterior. We use the
[full matrix lift](forest-cuts.md), with output rows indexed by states
and input functions on all states. At cut i one can use every
difference of two rows in S_i times any exterior fibre indicator.

By the [eight-cut result](eight-cuts.md), every proper subfamily
passes the dimension test. Thus failure requires dimension exactly
eight for the sum of the nine spaces, by Rado's theorem. Use rational
dimension throughout. The binary lower bounds in the earlier note
remain valid by integer minors.

Apply the incidence and order bounds (1) and (2) of that note at
m=9. In particular v, the size of the union V of the images, is at
most seven. The same search, caching pair lists by incidence counts,
gives the following numbers with partial symmetry breaking.

| v | families reaching the order test | bound below nine |
|---|---:|---:|
| 3 | 0 | 0 |
| 4 | 45 | 9 |
| 5 | 5871 | 3 |
| 6 | 16011 | 0 |
| 7 | 460 | 0 |

In every surviving five-state case a vertex x belongs to exactly
three images xyz, xy, xz. The exterior union indicators at these
cuts are independent. On y,z the pair indicators give the two unit
vectors by deletion of intervals from the triple cut, whereas the
triple indicator vanishes there and is nonzero elsewhere. Project
onto row x and add the other six cuts avoiding x to get rank at
least nine.

The surviving four-state cases are, up to labels,

* three distinct triples followed by all six pairs, or
* all four triples followed by five distinct pairs.

Sizes cannot increase in time. We next use the assumption of rank
eight to control the states **outside** V. Ignoring these states
during a replacement test could incorrectly discard a candidate.

## Extending the four coordinates

Label V by 0,1,2,3. For a triple missing x put g_x equal to its
exterior union indicator. In the three-triple case let 0 be the
state never omitted. On V each g_x restricts to the unit vector
at x, except possibly for the first triple, since every earlier
triple must meet the exterior of a later triple. The g_x are
independent even if that first restriction vanishes, since the
first function itself is nonzero.

For four triples these functions already supply eight dimensions,
two per triple. If the first restriction vanished, the entire space
would vanish in that input column. A selected pair avoiding that
state must separate it from its endpoints, by nonconstancy on the
earlier triple consisting of the pair and that state. This rules
out a zero first restriction.

For three triples the six dimensions supplied by the triples vanish
in column 0. Each pair yz within 1,2,3 must separate 0 from yz by
the earlier triple 0yz. These pairs add at least two dimensions as
seen in column 0. Suppose the first triple misses state 1 and its
restriction is zero. Choose two of these pair matrices independent
in column 0. Together with the six triple directions they span
everything, yet all eight vanish at output row 0, input column 1.
The pair 02 must separate 1 from 02, a contradiction.

In both cases restriction of the matrix span to the columns in V
is now injective, since the same eight dimensions survive there.
Its image is the full space on V with zero diagonal and zero column
sums. In particular an exterior block must meet V and each triple
has exactly one exterior block.

For three triples we still need g_0. For yz within 1,2,3 let x be the
remaining nonzero label. From the exterior union indicator of yz
subtract g_x if its restriction contains x. Denote the result by
h_yz. Multiplying this subtraction by the output difference y-z
is allowed because the triple missing x contains y,z. Each h_yz
restricts to the unit vector at 0. Sum the three resulting matrices
with cyclic orientations. Their restrictions cancel, so injectivity
gives cancellation everywhere. The three functions h_yz therefore
coincide. Call their common value g_0.

We have shown in both cases that for every label x and every output
difference supported off x in V, its product with g_x belongs to the
span. Consequently **every exterior indicator equals the sum of g_x
over the labels x in its restriction**. Multiply by a nonzero output
difference of its cut and use injectivity to see this.

Here are the exact possibilities needed for the computation.

* For a pair, every complementary label x for which the triple
  consisting of that pair and x occurs must be exterior. This follows
  by interval deletion. Thus both complementary labels are exterior
  except possibly for a pair yz within 1,2,3 in the three-triple case.
  Such a pair must have 0 exterior and can omit the other label.
  At most one pair can do so, since exterior unions are distinct.
  Call that pair exceptional. It has suffix rank two.
* In the three-triple case g_1,g_2,g_3 are disjoint indicators since
  every pair 0x has the sum of the other two as exterior union.
  At each state at least one of g_1,g_2,g_3 vanishes. The formula
  for h_yz using that label x then shows g_0 is also zero or one.
* Whenever two labels occur together as an exterior union their
  indicators have disjoint supports, by rational addition. Hence
  the only possible overlap is between the two labels complementary
  to the missing pair in the four-triple case, or complementary to
  the exceptional pair in the three-triple case. With three triples
  and no exception there is no overlap.

Thus a state has a mask of labels where g_x is one. The possibilities
are the empty mask, four singletons, and at most one specified doubleton.
Each label in V has its own singleton mask. Each suffix has rank two
or three. Rank two puts all exterior labels into one block, and rank
three separates the two exterior labels. These rules describe the
partition on all masks, even though some masks might never occur.

## Using shortestness

Relabel the triple omissions in chronological order as 1,2,3 or
0,1,2,3. Enumerate the ordered pair lists, the number of initial
rank-two suffixes (suffix rank is nondecreasing), and the possible
exception. Require T_l nonconstant on S_j whenever j<l.

For each of the eight consecutive selected intervals i to i+1,
let f be its word transformation. Enumerate the masks of f(x) on
the four x in V, with images of S_i running onto S_(i+1) as actual
labels. Check the following necessary conditions.

1. On V the partition given by T_(i+1) after f coincides with the
   partition of T_i.
2. For every l >= j+2, the map T_l after f is nonconstant on S_j.
   Otherwise replacing the interval j to l by this word shortens
   the reset, since its length is at most G.
3. At the transition from rank two to three, both target blocks
   hit by f(Q) are already hit by f(V), by condition 1 and the
   nonempty restrictions of the earlier blocks. Each label x for
   which some selected exterior union equals g_x must occur in a
   hit block of the target partition. Indeed f(Q) must meet the
   support of g_x, since otherwise f followed by that suffix would
   reset and G < t_1. If x is exterior at the target its whole
   support is a block. If x is central, that block is already hit
   by S_(i+1).

The computation allows independent choices for different intervals
and even allows unrealized masks. This gives necessary tests only.
The counts of patterns remaining are as follows.

| triples | after deletion test | after each successive interval |
|---|---:|---|
| 3 | 3696 | 1143, 424, 104, 38, 16, 7, 0, 0 |
| 4 | 2304 | 1656, 1054, 768, 184, 35, 1, 0, 0 |

No pattern survives. This proves the stated spacing result.

## Reproduction and scope

Run [the Python check](check-nine-spacing.py) from the repository
root with `python notes/check-nine-spacing.py` and assertions enabled.
It uses only the standard library and the earlier incidence routines.
This is an exhaustive finite part of a paper proof, without
proof-assistant formalization. The nine-cut example in the earlier
note is deletion-minimal and has a shorter reset. The present result
does not rule out all nine-cut obstructions on shortest words.
Selections with irregular spacing or an early start and the general
Cerny bound remain unresolved.
