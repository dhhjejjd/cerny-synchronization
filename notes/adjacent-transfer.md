# An adjacent exchange and the cost of a full transfer layer

The [successive-layer budget](skipped-levels.md) with the stated
uniform initial allowance can exceed the square on actual synchronizing
examples, even using the exact set of sizes eligible for the next
layer. A single exchange sends every remaining order into that layer.
We can use the same exchange directly on a boundary of the target.

## Two bounds from one exchange

Rescale the two generating reflections on Z/n so their offsets differ
by one. Suppose the alphabet includes a transposition of adjacent
residues in these coordinates, and some letter f has nonzero imbalance
h (indegree minus one) of period dividing m, a divisor of n. Additional
letters are unrestricted. The Černý bound holds in either case:

1. n ≥ 4m.
2. n = 3m, m = 3^u q^v with u,v ≥ 1, q prime at least 11, and
   h detects the primitive order m.

These hypotheses already give synchronization: conjugation by rotations
generates all adjacent exchanges, so any pair can be taken to a collision.

For a nonempty proper target S of size k let b be its longest cyclic
run of equal bits and s=min(k,n−k). Then b ≤ n−s. We claim S expands
by inverse image within

    b + m                                                        (1)

letters. Alternating reflections through length L−1 give L consecutive
offsets of one sign. Use rotations for odd L and reflections for even L.
A target sharing a frequency with h expands in at most m: its correlations
with h over m offsets are nonzero as a list for either sign by Fourier
multiplication and have mean zero. Each gain is realized by f followed
by the corresponding placement.

Otherwise take b offsets. The two exchanged points are sent to
consecutive positions. They cannot have equal bits at every offset,
since that would give a constant run of b+1. Pull S back by the
exchange followed by a distinguishing placement, at cost at most b.
Relative to the placement alone this changes the mask by a signed
difference of adjacent point masses. That difference is nonzero
at every nonconstant frequency. The placed mask still misses the
support of h. Thus the new target of the same size shares a frequency
with h and can be expanded within m further letters. This proves (1).

Start with one inverse collision step. Charge sizes 2 through n−1
even if skipped. The saving relative to n per step is at least
s−m. Its sum is floor(n²/4)−1−(n−2)m, nonnegative for n ≥ 4m.

## The case n=3m

At sizes with s ≥ m keep the saving s−m. When s<m and b ≤ n−m
there is no extra cost. It remains to handle b>n−m and targets
missing h. The long run consists of majority bits. The minority
is supported in a cyclic interval of length W=n−b<m, hence folds
to a nonempty binary mask modulo m of weight s, missing order m.
This holds for the complement too. Write r=m−W, so the folded mask
has at least r consecutive zeros. The excess in (1) is r.

We show

    3r ≤ m−s,       and if 3 does not divide s then qr ≤ m.

Put g=m/(3q). Absence of the primitive order means the mask is a
sum of functions modulo m/3 and m/q: every proper divisor divides
one of these. In each block x=z+gj, 0 ≤ j < 3q, the mask is
therefore additive in j modulo 3 and j modulo q. A binary additive
function uses only one of the coordinates because a nonzero change
in one summand forces both endpoint values. Thus each block repeats
a list of length 3 or q.

If r ≥ qg every block sees at least q consecutive zero entries,
impossible for a nonempty mask. Let r_z count the positions of the
zero interval in block z. They are consecutive within the block and
r_z ≤ q. A list of period q has at least 3r_z zeros. A list of
period 3 has at least q min(r_z,3) ≥ 3r_z zeros. Summing proves the
first bound. If r ≥ 3g all lists of period 3 are zero, and every
remaining list contributes a multiple of 3 ones. This proves the
second bound.

Charging both ends of the size range, the total excess is at most

    2 sum_{1 ≤ j < m/3} (m−3j)/3 + 2(2m/3)m/q
    < m²/9 + 4m²/(3q).

The middle sizes from m through 2m save floor(m²/4).
For q ≥ 11 and m ≥ 33 this covers the excess, since
1/4−1/9−4/33 = 7/396. Prepending the expansions gives the square.

## A realizable obstruction to the previous numerical test

Take n=3^a·11 for any a ≥ 4 and m=297. Use the reflections −x,1−x,
the swap (0 1) and one letter with imbalance h equal to the sum of
the following two periodic coefficient lists:

    period 33:    (1−X³)(1−X^11)
    period 297:   X(1−X^27)(1−X^99).

The first support is in residues 0,2 modulo 3 and the second in
residue 1. Adding one gives valid indegrees. The two lists detect
exactly orders 33 and 297 respectively, by evaluation on roots.
These are the skipped levels 1 and 3 for p=3, B=11.

The transfer graph has only two layers. Indeed the swap changes a
translate of h with unequal entries at 0 and 1 by a point difference
detecting every remaining order. This translate belongs to the sum
of the two initial primitive spaces. Linearity gives an edge from
at least one initial order to each remaining order. The initial
dimension is 20+180=200. By the [exact size theorem](skipped-levels.md)
there are (9−1)(11−1)=80 forced initial sizes. The previous allowance
c=m−1 thus gives

    1+(n−2)296+(n−201)(n−81) = (n−1)² + 16n+15,689.

This exceeds the square throughout the family. This comparison fixes
the previous cost allowances. It does not rule out a smaller initial
allowance or improvements to individual edge costs.

| n | layer estimate | square | boundary estimate |
|---|---|---|---|
| 891 | 822045 | 792100 | 790415 |
| 2673 | 7198041 | 7139584 | 6146640 |
| 8019 | 64432317 | 64288324 | 50593284 |

Run [the checker](check-adjacent-transfer.py) with Python 3.10+.
It checks the displayed spectra and budgets and exhausts the
nonempty binary block masks for moduli 15,21,33,45. The table gives
upper estimates, not exact thresholds. The proof has no proof-assistant
formalization. No priority claim is made. The adjacent exchange is
an extra hypothesis and the unrestricted reflection problem remains
open here.
