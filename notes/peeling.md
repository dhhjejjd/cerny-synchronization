# Ordered contractions of a moving tree

Let a complete deterministic automaton have n>=2 states. All words
act from left to right. After a prefix p, write R for its image.
Choose a list of distinct unordered state pairs E=(e_1,...,e_s),
positive prices c_i and words w_i. Write c(f) for the price of
a listed pair. A collapsed pair has price zero.

**Certificate.** Require that w_i collapses e_i and takes each later
pair e_j either to a singleton or to a listed pair, possibly earlier.
Require also

    |w_i| + sum_{j>i} max(0,c(e_j w_i)-c_j) <= c_i.             (1)

If a tree T of listed edges connects R, then the automaton synchronizes
within

    |p| + sum_{e in T} c(e).                                 (2)

Extra vertices are allowed if T spans a superset of R. In particular,
a singular first letter and a tree on its image with all prices n
give the Cerny bound. There is no requirement on permutation letters,
transitivity, or the existence of a reset before the test.

## Proof

Maintain a tree connecting the current image, starting with T.
Choose the least index i present in the current tree and apply w_i.
The image of a connected graph is connected after deleting loops and
identifying parallel edges. All noncollapsed edges are listed by
the order condition. Keep a spanning tree of that image graph.

The old tree pays c_i from its lost edge. All price increases together
are bounded by the sum in (1); deleting more edges cannot increase
the price. The total tree price therefore drops by at least |w_i|.
Also the number of vertices strictly decreases. At one vertex the
input has been reset, proving (2). The priority list stays fixed,
but the tree and the cuts obtained by removing its edges change
after each step. In contrast with [the fixed cut](split-return.md),
no bound on all pairs crossing a specified cut is required.

For fixed prices, pool and candidate words the order test is exact
by greedy elimination. From the unprocessed pairs remove any e
having a word collapsing it, mapping all other unprocessed pairs
into the original pool or singletons, and satisfying (1) on these
other pairs. Moving this e to the front of any feasible remaining
order never spoils another step: its constraints only lose a
nonnegative term or a membership test. Thus a stall proves
infeasibility for those data. With constant price n the pool can
only use pairs mergeable within n. Enumerating all words through n
or searching over pools can be expensive.

## Classical cycle in every degree

For n>=3 let a advance around the cycle and let b send n-1 to 0,
fixing all others. Start with b and the path on 0 through n-2.
List (i,i+1) for i=0,...,n-3 in increasing order, all priced n.
Use w_i = a^(n-1-i) b, indexing here from zero. It collapses the
chosen edge. A later edge (j,j+1) goes to (j-i-1,j-i), still on
the path. Hence the bound is 1+n(n-2)=(n-1)^2. The construction
recovers the classical word by repeatedly using the first edge.
For background on the classical example see
[the survey of synchronizing automata](https://arxiv.org/abs/2608.24245).
This example blocked the earlier fixed-cut sufficient condition
already in degree five.

## Why unequal prices matter

Take a=(3,2,1,4,0), b=(3,3,4,0,2) in image notation starting at
zero. Use prefix b. The following table is in priority order.

| pair | price | word | images of later pairs in order |
|---|---:|---|---|
| 02 | 4 | aaab | 02, 03 |
| 34 | 5 | baaab | 03 |
| 03 | 6 | abaaab | none |

These edges form a tree on {0,2,3,4}. Prices do not increase on
the later pairs, and (2) gives 1+4+5+6=16. The exact reset length
is 13. The example concerns the certificate, not optimality.

For this prefix no uniform price-five certificate achieves (2)
within 16. At most three tree edges are affordable, leaving no
extra vertex. All pairs mergeable within five are
02, 24, 34, 01, 13, 14. The first three are forced on the image.
The checker tries every pool containing these edges, including
optional edges incident with state 1, and exhausts transformations
through length five. All orders fail. A permutation first letter
would require four tree edges at price five. Longer prefixes and
other certificate systems are not excluded by this test.

## Checks and limits

Run [the Python checker](check-peeling.py) with assertions enabled.
For every unordered pair of distinct transformations in degrees
2,3,4 it uses subset BFS to identify synchronizing pairs and then
tests the uniform scheme after a singular letter. It uses the pool
of all pairs on that image mergeable within n. All 5, 270 and
25728 synchronizing pairs respectively pass. It checks the cycle
certificates through 50 states and the five-state separation above.

The reduction uses only elementary graph contraction and amortized
counting. There is no proof-assistant verification or priority claim.
We have no general construction of a pool and prices of affordable
initial tree cost with short local words. Allowing the full reset
as a prefix or as a single expensive move could make a search
circular. The sufficient test by itself does not prove the conjecture.
