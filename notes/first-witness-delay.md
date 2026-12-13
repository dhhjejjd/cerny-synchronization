# The first directed witness can cost n/2 − 1

A [directed witness](directed-boundary.md) x → y, x ≠ y, at cost d
means that every target containing y and omitting x expands by inverse
image within d letters. The word may depend on the target. The
[subgroup example](subgroup-witnesses.md) delayed generation of the
cycle but still had a cost-one witness.

**Theorem.** For every odd m=2k+1 ≥ 7 and integer b ≥ 2 there is a
three-letter synchronizing automaton in degree n=bm with two generating
reflections whose first directed witness costs exactly m−1. In
particular even a single witness may require n/2−1 letters for b=2.
Nevertheless every proper nonempty target expands within n−1, and
the reset threshold is at most

    1 + (n−b−1)m + (b−1)(n−1).

## The letters and the delay

On Z/n take A(x)=−x and B(x)=1−x. The third letter f sends each
state of residue 1 modulo m to its predecessor. It also exchanges
the two individual states k,k+1, fixing the rest. Its imbalance
h (indegree minus one) is +1 on residue 0, −1 on residue 1, and
zero elsewhere. Words are read left to right.

Every word of length at most m−2 has an m-periodic imbalance.
Indeed expand its imbalance as the sum of h pushed forward by the
suffix after each occurrence of f. This follows by adding the last
letter via h_(wg)=g_*h_w+h_g, where pushforward sums over fibres.

Track each such summand. The only operation that might destroy
periodicity is the exchange inside a later f. Before such a later f
there are at most m−4=2k−3 intervening letters. Modulo m, starting
at 0 or 1, the two reflections through length 2k−3 reach only
residues represented by integers from −(k−1) to k−1. To see this,
reduce to alternating words: even lengths through 2k−4 shift by
at most k−2, and odd lengths have offsets from −(k−2) to k−1.
The ordinary part of f either leaves a residue unchanged or restarts
it at 0. Thus before a first possible contact with the exchange
neither k nor k+1 (congruent to −k) is reached. Every such exchange
therefore acts trivially on the summand. A final string of reflections
always preserves periodicity.

Call a target balanced if it has equal counts on all residues modulo
m. It pairs to zero with every m-periodic zero-sum imbalance. For
any distinct x,y one can select one point from every residue, including
y and avoiding x, since b ≥ 2. This balanced target defeats x → y
through cost m−2. In fact no proper nonempty balanced target changes
size by any inverse word through this length.

## First witness

Put u=(AB)^(k−1), a shift by k−1, and v=u_*h. Then v is +1 on
residue k−1 and −1 on residue k. The collapse inside f does not
affect it, while the exchange gives

    f_*v = v + e_k − e_(k+1).

Since B_*h=−h, we obtain the identity

    h_(f u f) + h_(f B) + h_(f B u) = e_k − e_(k+1).

The lengths are m−1, 2 and m−1. A target containing k and omitting
k+1 has positive gain for at least one of the three words. This
proves the matching upper bound on the first cost.

## Using the long words only where needed

Here is a general sufficient test in degree n=bm with b,m ≥ 2
and the two generating reflections in coordinates where the offset
difference is one. Suppose

* some letter has m-periodic imbalance whose translates span the
  m-periodic zero-sum space, and
* modulo that space two word imbalances of length at most d equal
  opposite nonzero multiples of one adjacent point difference,
  with opposite signs.

Every unbalanced target expands within m. Its folded counts are
nonconstant, so the correlations with the first letter over m
consecutive offsets are nonzero as a list and sum to zero. Either
sign works since reversal preserves the entire span. The offsets
cost at most m−1 by alternating reflections.

For balanced proper nonempty targets both bits occur at least m
times. Consequently no constant run exceeds n−m. The n−m consecutive
offsets available through length n−m−1 place the adjacent pair
across some change. The placed target remains balanced, so the
periodic error terms vanish in its gains. One of the two words
expands it at total cost at most n−m−1+d. In particular d ≤ m+1
suffices for the square bound. The two words need opposite signs
only on the balanced targets.

In the example, translates of h are successive differences on the
m residues. Use f u f and f B u f. Their imbalances are h+f_*v and
h−f_*v, hence give the required signs with d=m. The expansion
argument proves synchronization directly. Begin with one inverse
collision step. Of sizes 2 through n−1 only the b−1 positive
multiples of m can be balanced. Charging even skipped sizes gives
the claimed bound. The [periodic criterion](periodic.md) also gives
the square for this family. The delay concerns the proof technique,
not a lower bound of comparable size on the reset threshold itself.

## Checks

Run [the checker](check-first-witness-delay.py) with Python 3.10+.
For k=3 through 7 and b=2,3 it enumerates all output count vectors
through length m−2 by merging identical distributions, and verifies
the word identities. For n=14 it independently uses reverse subset
BFS on all 16,382 proper nonempty targets and maximizes expansion
time separately on each ordered pair constraint. The minimum of
these maxima is 6. The largest minimum expansion time on balanced
targets is 12. These finite checks are not a formalization.

This rules out a universal sublinear bound on the first witness
cost. Neither the two conditions of the balanced-target test nor
the general two-reflection bound are established in full generality.
