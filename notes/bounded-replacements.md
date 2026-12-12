# How long must a shortening replacement be?

For a reset word W, let ρ(W) be the minimum length of a word v
that can replace a strictly longer contiguous factor of W and leave
a reset word. Allow the empty word and factors touching either end,
including W itself. Put ρ = ∞ if there is no such replacement.

**Theorem.** For k ≥ 2 and r ≥ 1 put H = r+1 and M = 2^(k−1).
There is a strongly connected complete six-letter automaton with

    n = 2k + 3H,    reset threshold = H+2,

and a reset word W with

    |W| = H(M+1),    ρ(W) = H.

For k ≥ 9 a set of M internal cuts of W violates the dimension
inequality (2) in [Cut spaces of shortest reset words](shortest-cuts.md).

Thus for each fixed 0 ≤ α < 1/3, testing **all** intervals against
**all** replacements of length at most floor(αn) still permits
exponentially long words. Take r = ck for a fixed positive integer
c with c/(2+3c) > α and let k grow. In this family the first useful
replacement is only two letters shorter than an optimal reset.

## Construction

Use the classical binary de Bruijn cycle of order k−1, starting with
the all-zero window. Such a cycle is obtained by taking an Euler tour
on length-(k−2) strings, with one edge per length-(k−1) string from
its prefix to its suffix. The graph is balanced and strongly connected.

Let s_0,...,s_(M−1) be the cyclic length-k windows. Their length-(k−1)
prefixes are distinct. The zero window must be preceded and followed
by 1, so

    s_0 = σ = 00...01,     s_(M−1) = τ = 10...00.

The all-one window is followed by 0, giving s_b = 11...10 for some b ≥ 1.
A shift dropping the first bit and appending either bit can reach
only s_(u+1 mod M) among listed windows from s_u, by prefix uniqueness.

States are data (i,x) with 0 ≤ i < k and x a bit, clocks C_t,
guards T_t and anchors Z_t with 0 ≤ t ≤ r. Identify a string s with
the set of k states (i,s_i), using zero-based positions.

* On data, A writes the bit of σ at the same position. Letters c,J
  fix data. R decreases the position by one modulo k. F does the
  same and flips the bit precisely when leaving position zero.
  D sends a bit agreeing with τ at its position to Z_0 and any
  disagreement to T_0.
* On clocks, A sends all to C_0 and J fixes them. Letter c advances
  one step, with overflow to T_0. Commands R,F,D at C_r give
  C_0,C_0,Z_0 respectively. At every other clock they give T_0.
* On guards, A advances one step with T_r going to C_0. J fixes
  guards and every other letter sends them to T_0.
* On anchors, J advances one step with Z_r going to data (0,0).
  Every other letter sends them to Z_0.

The data form a single F-cycle. D accesses both guard and anchor
chains. From T_0 use A^H to reach C_0, then c^r D to reach Z_0.
From Z_0 use J^H to return to data. These paths and their intermediate
states give strong connectivity.

The word D J^H D resets to T_0 since the first D has image {Z_0,T_0}
and (0,0) disagrees with τ. For the lower bound consider length at
most H+1. Without a run J^H, Z_0 stays among anchors and T_0 cannot
reach them, since it needs H advances then r ticks and D. If the
word starts with J^H, all data survive and no single letter collapses
the full data set. Otherwise a run J^H must have exactly one preceding
letter and nothing after it. T_0 remains a guard and Z_0 ends in data.

## The long word

Start with A^H. For each u from 0 to M−1 append c^r followed by
one command. Use R or F to take s_u to s_(u+1), choosing F exactly
when the outgoing and incoming bits differ. Use D in the last block.
At each cut

    i = H + uH + t,    0 ≤ t ≤ r,

the prefix image is exactly s_u together with C_t and Z_0. The last
D resets to Z_0. Write L = |W|.

At a cut j = H + aH + p the unedited suffix sends C_p to Z_0
and every other clock to T_0. Indeed the first command requires
exactly the remaining ticks. It sends precisely the data in s_a
to Z_0 and the other data to T_0 because the intervening data moves
are permutations. All anchors finish at Z_0 and all guards at T_0.

## No replacement of length below H works

Keep the prefix of length i, insert v of length d < H, then keep
the suffix from cut j with j > i+d. Track the original Z_0.
It stays among anchors since only v can contain J. Thus every
tracked state must finish among anchors for a reset.

If j ≤ H the edited initialization has length below H. The original
T_0 is still a guard when the first c arrives and remains one.
For j > H the retained suffix has no A. In particular any T_0
created during v or that suffix remains a guard at the end.

Suppose i < H < j. The original T_0 is at T_i and must complete
its advance to C_0 during v. Before that happens only A and J
are possible, since any other letter returns it to T_0. At most
i+d−H < H letters then remain in v, too few for a valid command
from C_0. Hence the data become σ and the clock ends at C_p with
p ≤ i+d−H. The empty suffix cannot work. The suffix test above
forces j = H+p ≤ i+d, a contradiction.

Now let i = H + uH + t. No clock error is possible. Before a first
command, A would require another H letters to execute it legally.
If the first command is R or F, another command requires H more
letters. A first D is treated separately below.

* If D occurs, a previous R or F is impossible by spacing. A valid
  D requires s_u = τ, or some data reach T_0. Hence u = M−1 and
  d ≥ H−t = L−i, already too long.
* Without D the clock survives, so j < L. If A occurs, no command
  can follow the last A. Data return to σ and the clock ends at
  C_p with p ≤ d. Thus j = H+p ≤ i+d.
* With neither A nor commands, the data remain s_u and the final
  phase p is at most t+d. Hence j ≤ i+d.
* With one R or F and no A or D, reaching phase p costs at least
  H−t+p. The only possible matching block is u+1 modulo M.
  Consequently j ≤ H+(u+1)H+p ≤ i+d.

This covers empty replacements as well.

## A replacement of length H

Keep A^H, insert J^H and resume just before the command of block b,
at j = H+bH+r. The removed length bH+r exceeds H. The anchor
becomes (0,0), already in σ. The clock is at C_0 instead of C_r
and every data bit disagrees with s_b, the complement of σ.
The suffix therefore sends the entire image to T_0. This proves
the exact value of ρ.

## A deficient set even below the square

Use the M cuts at phase zero. In the rational sum-zero space the
prefix images are supported on the 2k data states, C_0 and Z_0.
Their joint span thus has dimension at most 2k+1. The suffix at
each cut has two fibres. Its row space on the sum-zero space is
generated by the indicator of the fibre going to Z_0, modulo constants.
On non-data states these indicators coincide. On data their differences
lie in the span of the k differences between the two coordinate
functionals at each position. Thus all suffix rows together span
at most k+1 dimensions. The sum of the cut spaces lies in the tensor
product of these two common spaces, so

    dim sum A_i ≤ (2k+1)(k+1) < M    for k ≥ 9.

The strict inequality starts at 190 < 256 and the polynomial grows
by a factor below two thereafter. This failure need not follow
from the length alone.

| k | r | n | Length | (n−1)² | ρ | Threshold |
|---|---|---|---|---|---|---|
| 9 | 9 | 48 | 2570 | 2209 | 10 | 12 |
| 9 | 20 | 81 | 5397 | 6400 | 21 | 23 |

The second row separates failure of the proposed cut criterion
from simply exceeding the square. Neither word is shortest.
Inequality (2) for a suitable shortest word remains open, as does
the general Černý problem here. A proof using replacement tests
with this length cap alone would also apply to the words above.

## Checks and scope

Run [the Python verifier](check-bounded-replacements.py) with
`python notes/check-bounded-replacements.py` from the repository root.
It imports the cycle generator from [the earlier check](check-shortest-cuts.py).
Search starts simultaneously from all prefix images. At depth d ≤ r
it keeps the earliest prefix i for each image U and discards a pair
if the same image was reached from an equally early or earlier prefix
at a smaller depth. Any continuation witnessing a shortcut would
work there too, with at least as much budget. Intersecting bit sets
of suffixes identifying pairs in U gives the latest cut j whose suffix
resets U, including the empty suffix. A shortcut exists exactly when
some such j exceeds i+d. Cut zero can be omitted since it never wins.
The code also checks connectivity, the explicit jump, and the true
threshold by a separate breadth-first search from the full set.

[Lean arithmetic](BoundedReplacements.lean) was checked with Lean
4.33.1 and Std. It covers the numerical implications of the timing
cases, the jump length and the polynomial comparison. The transition
analysis, existence of the windows and tensor argument are paper proofs.
The construction extends the deletion example in the preceding note
using the classical de Bruijn cycle. No priority claim is made.
