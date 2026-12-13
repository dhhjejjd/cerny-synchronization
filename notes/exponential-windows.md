# Exponentially many consecutive windows on a unique shortest reset

A linear bound on the number of consecutive [two-block windows](four-dimensional-windows.md)
in terms of their joint dimension fails, even with shortestness
and strong connectivity.

**Theorem.** For each integer k ≥ 1 there is a strongly connected
complete deterministic automaton with a unique shortest reset word
having

    w = 2 binom(3k,k) − 1

windows at consecutive odd starts 1,3,...,2w−1. Their planes have
joint rational dimension exactly 6k−1. All the enlarged cut spaces
of this word, including position zero, nevertheless admit simultaneous
independent rank-one representatives.

Here a window means three consecutive two-block suffixes whose
indicator functions span a plane modulo constants. Adjacent windows
share one time, and their two assigned witness positions are disjoint.
The dimension statement concerns the span of the planes. It does
not require each plane to occur as the intersection of two larger
labels in a link graph. The construction uses a growing alphabet
and many auxiliary states. The exponential comparison is with
function-space dimension, not automaton size.

## A prescribed sequence of binary suffixes

Use a data set X with two disjoint pools of 3k points each. Enumerate
every 2k-subset of each pool exactly once in a single alternating list
A_0,...,A_w. For i from 1 to m = 2w+1 define the good sets by

    S_(2j+1) = X minus A_j,
    S_(2j+2) = A_j union A_(j+1)       (j < w).

Each has size 4k. They are distinct: the odd sets have pool sizes
k and 3k in some order, the even ones have sizes 2k and 2k, and
their intersections with each pool recover the two adjacent entries.
Thus any two different good sets intersect and neither contains the
other. Also S_1 union S_3 = X.

The three complements in each window are A_j, the remainder outside
the two adjacent entries, and A_(j+1). These partition X into three
nonempty blocks, giving rank two modulo constants. Across all windows
the odd complements already span every function on X. On either pool,
swapping one element of a 2k-subset supplies every coordinate
difference, and any one indicator has nonzero coordinate sum.
Passing to functions modulo constants gives dimension 6k−1.
Since binom(3k,k) ≥ 3^k by the product formula, no polynomial in
dimension bounds w. We now realize exactly these suffixes.

## Realization by deterministic commands

More generally take m ≥ 3 proper nonempty good sets on X, pairwise
intersecting and incomparable, with S_1 union S_3 = X. Choose D ≥ 2
at least the largest size of any good set or its complement. In the
family above D = 4k works. Put H = m+1. Use states

    (x,b,u,t) in X × {0,1} × {0,...,D^m−1} × {0,...,H−1}.

The second coordinate is a tag, u stores m base-D digits, and t
counts consecutive ticks up to H−1. Choose representatives x_0 in
S_m and x_1 outside S_m. Take letters a_1,...,a_m,z,c.

* Command a_1 has target S_1. For j ≥ 2 command a_j has target
  S_j when x is in S_(j−1), and X minus S_j otherwise.
  Replace x by the element of the target with zero-based index
  (u mod D) mod (target size), in a fixed ordering. Preserve b,
  replace u by floor(u/D) and set t to zero.
* The letter z preserves x,b, increments u modulo D^m and sets
  t to zero.
* The tick c increments t when t < H−1. Otherwise put
  v = 1 if x is outside S_m and 0 otherwise, and send the state
  to (x_v,v,0,H−1). Further ticks fix both representatives.

This is a complete automaton. It is strongly connected. Powers of z
allow any digit register in phase zero. A prescribed run of j ≤ m
initial commands can therefore reach any chosen datum in S_j,
since each digit can select any member of the next good set.
The first and third good sets cover X. Thus one can reach either
side of S_m and use H ticks to set either tag. From there reach
the desired datum with that tag, choose the final register with z,
and use fewer than H ticks for the desired phase.

## Shortestness and uniqueness

The word a_1 ... a_m c^H resets every state. After command i the
data lie in S_i, and the final ticks give the representative of
tag zero. Starting at any datum just before the remaining commands
after i, membership in S_i is carried exactly into membership in
S_m. Thus the actual suffix after i commands has exactly the
prescribed two fibres for every 1 ≤ i ≤ m. All functions above
are simply pulled back from X, preserving their rank.

For a lower bound start from all states with t = 0. Both tags
survive until a run of H ticks has occurred. In a word of length
at most m+H there is room for at most one maximal run of that
length or longer. If both sides of S_m are present when it begins,
both tags occur again after it and persist to the end. Hence the
prefix before this run must send the data entirely into S_m.
Its length is at most m.

Here is why the finite register enforces the necessary choices
in every such prefix. After p commands, for each reachable datum
and tag all residues of u modulo D^(m−p) are available. This holds
initially. Ticks before the run preserve the register, z permutes
its residues, and each command can select any target element by
the low digit independently of the remaining m−p−1 digits. This
proves the assertion by induction. No nondeterministic transitions
are needed.

Consequently the possible data sets before the run evolve exactly
among X and the S_i. The first command type a_1 always gives S_1.
Command a_j for j ≥ 2 gives S_j from S_(j−1) and X from every
other listed set, by intersection and incomparability. Other
letters leave the data set unchanged. The only listed set contained
in S_m is S_m itself. Reaching it in at most m steps requires
exactly the ordered commands a_1 through a_m. This proves both
the lower bound and uniqueness. The reset threshold is 2m+1.

## Why the enlarged test survives

The [enlarged spaces](eleven-slots.md) allow output differences
on the actual prefix image. At each position 0 ≤ i ≤ m choose two
states differing only in the tag, with phase zero and register
D^(m−i)−1. Use any datum at i = 0 and a datum in S_i otherwise.
These choices are available by the register argument, since the
ordered commands simply discard i digits. At position m+j for
1 ≤ j < H use a datum in S_m, register zero and phase j, again
with both tags. The chosen pairs have disjoint supports.

Tensor each difference with any nonzero covector of the current
suffix, using the next suffix at position zero. These exist by
shortestness. Disjoint output supports give independence of the
whole list. Thus long strings of windows alone cannot account for
the dimension test: the output directions matter as well.

## Verification and scope

Run [check-exponential-windows.py](check-exponential-windows.py)
with Python 3.10+ and assertions enabled. For a small instance
of the general realization, take three good sets each missing a
different point on three data points, D = 2. The checker builds
all 192 states, checks strong connectivity, the suffix fibres,
the disjoint pairs and the unique shortest word of length seven
by breadth-first search on 8,967 reachable subsets.

For the exponential family it checks the data and exact rational
rank for k = 1 through 5 and the support transitions for k = 1,2.
The full exponential machines are handled by the proof, not by
enumerating their state sets.

| k | windows | dimension |
|---|---:|---:|
| 1 | 5 | 5 |
| 2 | 29 | 11 |
| 3 | 167 | 17 |
| 4 | 989 | 23 |
| 5 | 6005 | 29 |

This is a paper proof with finite checks, without proof assistant
formalization. It does not refute the enlarged-space criterion or
settle the general Černý conjecture.
