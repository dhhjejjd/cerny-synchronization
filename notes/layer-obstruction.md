# A loss in the forest layers on unique shortest words

**Theorem.** For every integer k ≥ 6 there is a strongly connected
complete binary automaton on 72k−168 states with a unique shortest
reset of length 17k. Nine internal positions have
[forest-layer score](forest-layers.md) eight. Nevertheless all 17k
enlarged spaces admit simultaneous independent rank-one representatives.
There is also a computer-checked five-letter example on 24 states
with reset threshold 21.

Thus the implication from the forest test to independence is strict
even for unique shortest words. The forest test cannot be universal
by choosing a different shortest word. Neither the enlarged-space
question nor the Černý conjecture is refuted.

## Decoder

Use the [weighted four-state construction](delay-obstruction.md)
with images in order 0,1,2,3 and its cost I certificate.

    letter   map    cost    tag
      a      0231     2     11011
      b      0132     1     101
      c      0223     1     111
      d      2300     5     110101

The unique cheapest reset is W = cabcbadabc, of cost 17.
For command z prepend 000 to its tag and append ones to reach
length k times its cost. Call this the full code. Remove the first
zero to obtain its short code. Full codes act by their maps. A short
code acts by the identity, except that short d acts by c.

States are pairs of a datum and a phase. Phases are all distinct
proper prefixes of the eight codes, including the empty string.
On a bit, append it to the phase, apply the indicated map if the
result is a code, and take the longest suffix that is a proper prefix
as new phase. The full code takes precedence when both lengths could
match. At k = 6 there are 66 phases by counting prefixes. Each unit
increase adds twice the sum of the costs since only the unique tails
grow, giving 18k−42 phases.

The tags are prefix free, start and end in one and have no consecutive
zeros. After two consecutive zeros the phase is 00 or 000, and after
three it is 000. No command ends on a zero. Reading the tag and
padding from the corresponding marker completes exactly one command
and returns to empty phase. In particular every full code acts from
every phase and clears it. This also proves strong connectivity using
the strongly connected base action followed by any desired proper
prefix from empty.

Starting from empty phase, each completion consumes a disjoint block
of input. Indeed the phase before completion is a suffix of the input
since the previous completion, and completion clears the phase.
Every applied base letter costs at most the consumed length divided
by k, strictly less for short d since 5k−1 > k. On all four data
in empty phase a reset must therefore have length at least 17k.
Equality requires a concatenation of full codes encoding W. This
word resets all phases, proving uniqueness.

## The nine boundaries

Write D_i for the map of the base suffix after i letters of W.
Consider the position just after the first i full codes. Its actual
suffix acts by D_i on every phase. The following table gives the
prefix data in empty phase, the partition of D_i and the dimension
r of the sum of the current and next suffix row spaces modulo constants.

    i    data     partition    r
    1    023       023|1       2
    2    013       013|2       2
    3    012       012|3       2
    4    02        02|13       2
    5    03        03|12       2
    6    01        01|23       2
    7    23        23|0|1      3
    8    13        13|0|2      3
    9    12        12|0|3      3

To check r, deleting the next bit leaves a short code followed by
full codes. Phases ending in zero read the full action, all others
the short action. For rows 1 through 5 both suffixes have two images.
At row 6 the short d acts by c, and the images of c and d together
hit only two blocks of D_7, namely 23 and 0. Thus the next suffix
still has two images. In each case the next suffix separates the
current prefix, giving a new direction.

At rows 7 and 8 the two partitions have three blocks each and both
isolate datum 0 across all phases. They are distinct by deletion,
so their function spaces modulo constants intersect in exactly one
dimension. At row 9 the next suffix has four images, applying c
or identity. Its partition refines the current partition since c
is idempotent. This gives the last height three.

The first two layers each have graph rank three, and the third
contains only the triangle on 1,2,3, of rank two. The total is eight.
The checker verifies that every proper subset of these nine passes.

## A uniform certificate retaining the actual functions

Group all positions before bits by the proper full-code prefix p
already read in the current command, including empty p. Number the
commands by i = 0,...,9, so the next command is W[i]. At the position
in group p belonging to command i, the prefix image contains all
base prefix data at i in phase p, by starting from empty. Different
groups thus allow disjoint output rows.

For each group use eight input states, four data in each of two
phases in the order specified below. Take the actual remaining suffix
except in the empty group, where we use the suffix one bit later.
Both are allowed by the enlarged spaces.

* For p empty or p = 0, use phases 0 (the one-bit string) and empty.
  The remaining part begins with the short code. The two actions on
  data are D_i and the short action followed by D_(i+1).
* For length at least two use phases p and empty. The two actions are
  D_i and D_(i+1). Indeed from empty the remaining part of the current
  code contains no 00, ends in one and returns to empty without an
  action.

All these maps finish in empty phase. The following table works for
both cases. An output pair denotes its coordinate difference within
phase p. The integer mask encodes the restriction of one suffix fibre
indicator to the eight inputs, with bit 0 for the first datum in the
first phase and bit 4 for the first datum in the second phase.

    i       0   1    2    3    4    5   6    7    8   9
    pair   01  02   01   01   02   03  01   23   13  12
    mask   32  66  132  168  106  198  28  172  106  32

Direct substitution verifies the fibres and pair membership.
Each mask vanishes at bit 0, so the same bits give coordinates on
input differences against the first input. The ten products have
binary rank ten by elimination, hence rational rank ten by an odd
minor. Use the corresponding actual fibre on all states. Each group
needs only a subset of this table, since a prefix occurs at most
once per command. Restricting a relation to its output rows and
then its eight inputs proves independence group by group. This is
where the actual functions recover information discarded by heights.

## Small example and checks

For the 24-state example take data with timer 0 through 5. A tick
raises the timer capped at 5. Commands a,b,c,d require respectively
2,1,2,6 units counting the command itself. Apply the map when paid,
otherwise the identity except that d with timer 4 applies c.
Every command clears the timer. Encode W with exactly enough ticks
before each command. The same boundary images and heights hold.

Run [check-layer-obstruction.py](check-layer-obstruction.py) using
Python 3.10 or newer with assertions enabled. It uses the earlier
[delay checks](check-delay-obstruction.py) and
[layer routines](check-forest-layers.py). It verifies the base cost
certificate and the two eight-input templates. For the timer and
binary cases k = 6,7 it checks connectivity, unique shortest resets
by subset BFS (89, 1015, 1292 reachable subsets respectively),
all 511 boundary selections, and independent representatives for
all positions by binary exchanges. The nine actual enlarged spaces
have binary ranks 15,16,16 respectively. The timer result uses these
finite checks. The infinite argument is a paper proof with finite
linear algebra, without proof assistant formalization.
