# Tight prices and simultaneous edge changes

We study the [ordered tree certificate](peeling.md) with a one-letter
prefix. Each listed unordered pair e has a fixed positive real price
c(e) and a fixed word w_e collapsing it. On selecting the first edge
present, its price must pay for the word and all positive increases
on later listed edges. Each later image must be listed or collapsed.
The certificate charges the prefix length plus the initial tree price.

**Results.** With budget (n-1)^2, exact pair distances fail as
prices on every classical cycle of degree at least four. On an
explicit six-state automaton no prices at all work. A modified rule
accounting for simultaneous changes attains 25 there. These are
obstructions to a particular proof method. For background on
extremal examples see [Volkov's survey](https://www.mathnet.ru/links/b6f5220acb568e80cb761af0f332bbd1/rm10005_eng.pdf).

## Equality along a run

Suppose the shortest reset has length equal to the budget.
Every inequality in the tree construction must be tight. Otherwise
continuing the construction would give a shorter reset. In particular:

* The initial tree cannot span all states after a nonempty prefix.
  If it did, the construction on that tree alone would reset the
  whole automaton without paying for the prefix.
* At every move only the selected edge collapses. Every other tree
  edge survives with price at least its old price. No parallel edge
  or cycle can be discarded. Any such loss or price decrease would
  give a strict saving, since the rule charges all positive increases
  and gives no credit for decreases.
* Thus the tree loses exactly one vertex per move. When the initial
  vertices are exactly the prefix image, each move contains one
  rank drop. The cut ending the move may slide past this drop,
  up to just before the next one.
* Each price is at least the shortest merging distance of its pair
  since it pays for a word merging that pair. At every cut the
  current tree price equals the remaining length.

## Classical cycle

Let a increment modulo n and b send n-1 to 0, fixing the rest.
The unique shortest reset is b followed by n-2 copies of
a^(n-1)b. Indeed trace inverse images of its output singleton.
Every b strictly increases size: if its preimage were contained in
the target, deletion would still reset by monotonicity. A shortest
reset cannot end in a permutation or start with one. Hence the
first inverse growth starts at 0. After j growths
the interval is
{n-1,0,...,j-1}. A further inverse b requires 0 present and n-1
absent. The inverse rotations must put the first point of the
interval at 0, costing at least n-1 copies of a, and this minimum
works at each stage. This proves uniqueness and the square length.

The first letter b leaves the path of vertices 0 through n-2, with
no extra vertex possible by tightness. Suppose every listed price
is its pair distance. Each chosen word must then stop at the first
collision of its pair. Thus all remaining moves are a^(n-1)b,
each collapsing 01 on the current interval. Each costs n, so the
selected edge of price n cannot pay for any increases. Tightness
precludes decreases as well. Every initial edge must
therefore have price n. But the penultimate tree on 0,1,2
contains 01 and either 12 or 02. Pair 12 merges within n-1 letters.
For 02 the first effective b requires at least n-3 rotations, since
one point must reach n-1. Within n steps the first effective b
can only occur after n-3 rotations (giving {0,n-3}) or after n-1
rotations (giving {0,1}). In the first case neither b nor ab can
merge {0,n-3} for n>=4, and the second case leaves no time.
Thus neither other edge has distance n. This argument concerns
distance pricing only: with other prices cuts could slide.

## A price-independent obstruction

Use states 0 through 5 and image lists a=(1,3,4,0,5,2) and
b=(2,2,1,3,4,5), in reading order. The finite proof below uses
[the standalone checker](check-tight-prices.py). Subset BFS keeps
all shortest histories to each reached set, discarding previously
visited layers. The only shortest resets have length 25. Grouped
at rank drops they are

    b | aab | ababaab | babaab   | aababaab
    b | aab | ababaab | bababaab | babaab

The initial image after b is {1,2,3,4,5}. No sixth vertex can be
added. There are 125 labelled trees on these vertices. For each
reset, cut the suffix into four moves containing one drop each.
There are 7 times 6 times 8 choices on the first path and 7 times
8 times 6 on the second, for 84000 tree and cut cases altogether.

For each case maintain a lower bound L on each pair price, initially
its exact BFS merging distance. Before each move reject if current
tree lower bounds sum to more than the remaining length. Reject if
the move does not collapse exactly one tree edge or if that edge
was previously selected with a different word. For every surviving
edge f with image g set L(g) to max(L(g),L(f)). All bounds remain
valid by tightness, even when several updates are chained. Replace
the tree by its image with the collapsed edge removed.

Every case is rejected. This is an exhaustive proof with integer
computations even for arbitrary positive real prices. No search
over prices, unused pool edges or priorities is necessary, since
the rejection tests hold for every such choice. The conclusion
does not cover longer prefixes.

## Repair by simultaneous accounting

More generally take a collection of allowed edge sets on Q and
a positive price on each pool edge. Start with an allowed connected
graph spanning the prefix image. For each allowed nonempty set S
supply a nonempty word v such that the set T of distinct nonloop
image edges is allowed and

    |v| + sum of prices in T <= sum of prices in S.

This suffices by telescoping: connectivity of the evolving graph
persists, and no edges means the connected image is one point.
In particular a price decrease on one edge can be spent on another
when their simultaneous presence is guaranteed. The collection
need not be closed under taking subsets.

For the example use prefix b, the following priority table, and
the first present edge. Write xy for an unordered pair.

| edge | price | word |
|---|---:|---|
| 13 | 4 | aab |
| 45 | 7 | ababaab |
| 25 | 6 | babaab |
| 24 | 8 | aababaab |
| 15 | 6 | never first |

Forbid 13 together with 45, and 45 together with 25. Require
15 to have either 13 or 45 present. In the presence of 13, require
15 to imply 24 and 24 to imply 25. The initial tree is
{13,15,24,25}. In its first move 15 and 24 exchange, so the rise
from 6 to 8 cancels the fall from 8 to 6. Edge 25 becomes 45,
using the remaining unit from 13 after paying for aab.
The successive tree prices are 24,21,14,8,0.

Run the checker with Python 3.10+ and assertions enabled. Besides
the obstruction, it verifies closure and the inequality for all
11 allowed nonempty sets among the 32 possibilities. This is
computer-assisted verification without a proof assistant. There
is no general construction of a small family of allowed sets.
Encoding just the trajectory of a known shortest reset could make
the criterion circular. The general conjecture remains open.
