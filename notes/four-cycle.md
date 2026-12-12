# A four-cycle is necessary in the prime test graph

Keep the hypotheses of the [cycle obstruction](cycle-obstruction.md).
The degree n is odd, the two reflection offsets differ by a unit,
and a rank n−2 letter has two double outputs and incomparable matching
periods m,l. Write g = gcd(m,l), D = m+l−g and W = V_m + V_l, where
V_j consists of columns factoring modulo j. As before, a label passes
if on each block modulo g it depends only on the row modulo m or
only on the column modulo l. The choice can vary between blocks.

The graph G has the primes dividing m or l for which every letter's
output residue passes. Join two vertices if their product divides
m or l and passes for every letter.

**Theorem.** In a synchronizing automaton, if G has no four-cycle,
every nonempty proper target expands by inverse image in at most n
steps. Consequently the reset threshold is at most (n−1)². Here
a four-cycle need not be induced. There is no restriction on longer
cycles, the number of prime factors or their exponents.

The new point is a restriction on binary functions on finite products.
It also sharpens the description of possible failures when G is
triangle-free.

## The interaction graph

Use the Chinese remainder coordinates of Z/n, one for each *full*
prime-power divisor. For any binary indicator S, let K have the
coordinates used by S as vertices. Join a,b when some choice of
two levels of a and two of b gives a nonzero mixed difference
Δ_a Δ_b S, with all other coordinates fixed. A difference subtracts
the value at one level from the value at the other.

Equivalently, the two base primes divide some Fourier order of S
together. Indeed a difference by a generator on a coordinate
multiplies a character by a nonzero factor exactly when that
coordinate is used. Fourier independence proves both directions.
A missing edge means every difference in one variable is independent
of the other. For fixed level choices, Δ_a Δ_b S can depend outside
a,b only on their common neighbours, by commuting the differences.

**Path lemma.** Suppose ab and cd are edges on four distinct vertices
while ac, ad and bd are absent. Then some outside vertex is adjacent
to all four.

Otherwise the two sets of common neighbours for ab and cd are
disjoint and exclude all four vertices. Choose levels witnessing
each edge and simultaneously fix the outside coordinates so that
both mixed differences are nonzero. This is possible since the
two witnesses depend on disjoint sets. On the resulting box Δ_a S
depends only on b and Δ_d S only on c. The former changes with b
and the latter with c. Choose b and c independently to make both
nonzero. On this a,d rectangle S is additive because ad is absent.
An additive binary rectangle cannot vary on both axes: a nonzero
change forces the two endpoints to be 0 and 1 in a fixed order.
This proves the lemma.

**Consequence.** If K has any simple cycle of length at least four
then it has a four-cycle. Take a shortest cycle among those of length
at least four. If longer than four it has no chord, since a chord
would give a shorter cycle of length at least four. Apply the path
lemma to four consecutive vertices a,b,c,d. The outside neighbour
v gives the cycle a,b,c,v,a, a contradiction.

## Applying the lemma

By the [previous proof](cycle-obstruction.md), failure of n-step
expansion in a synchronizing automaton forces an induced cycle of
length at least four in the target's prime-power graph. Its vertices
on the cycle have distinct base primes: two levels of the same prime
are adjacent with nested closed neighbourhoods. Thus projection
gives a simple cycle in K. Also K is a subgraph of G by the
balanced-list and output-label argument there. The consequence
above forces a four-cycle already in K and hence in G. One initial
collision step and at most n−2 expansions yield the reset bound.

## When G is triangle-free

In this case a failing target must use exactly four base primes
and K must be a four-cycle. Here are the details.

K is connected for a nonconstant binary function: disconnected
components would give an additive sum on independent coordinates
by Fourier inversion, so at most one could vary. In a triangle-free
K the path lemma forbids an induced path on four vertices. Thus K
is bipartite (a shortest odd cycle would be induced and have length
at least five), and complete bipartite (a shortest path between
nonadjacent opposite vertices would contain an induced four-vertex
path). Both parts have at least two vertices because K has a cycle.

Call the parts X and Y. Fourier inversion expresses S as a sum of
one-coordinate and cross-pair functions, since a term using three
coordinates would make a triangle. Fix two coordinates i,j in X.
For each y in Y one can choose a contrast between two levels of y
whose difference varies with both i and j. Indeed levels of y are
partitioned by equality of their effects on i, and likewise for j
(compare differences on each coordinate). Both partitions are
nontrivial. Some pair is separated by both: if all pairs across
the first partition were equivalent in the second, the second
partition would be trivial.

This contrast is an integer-valued additive function of X in
{−1,0,1}. Its range width is the sum of its summands' widths.
Thus only i,j vary, each through two levels one unit apart. Its
support is the two diagonal boxes of a two-by-two partition of
their levels. Contrasts for distinct y have disjoint support:
with X fixed the binary function on Y is additive. A second such
contrast vanishes throughout both diagonal boxes of the first.
By additivity it is constant on each row group and column group
in its respective summands, so its support is exactly the two
off-diagonal boxes. A third is impossible. Thus |Y| = 2 and by
symmetry |X| = 2. Other prime divisors of n need not be used by S.

## A second round of label tests

For a possible failure let T be any divisor of n known to be a
multiple of the target period. Initially take the product of the
highest passing power of each prime, testing all letters and requiring
each power to divide m or l. This is valid by the character argument
of the previous note. Put a = gcd(T,m), b = gcd(T,l), c = gcd(a,b)
and d = a+b−c. The target belongs to V_a + V_b by its Fourier support.

Use d placements weighted by the coefficients of

    (1 + X + ... + X^(a−1)) (1 + X^c + ... + X^(b−c)).

All coefficients are positive and the normalized weights give constant
average. The placements span all translates of the chosen orientation
by cyclic dimension. Prefix by any word of length at most D−d+1.
The length rule puts all pullbacks in W. As in the one-letter test,
the odd-order chord identity then forces every order of S, and all
its divisors, to pass for every such prefix. Thus the graph may be
pruned using these words. If no vertices remain, even without a
synchronization hypothesis all proper targets expand, as a nonconstant
target must use a prime. If no four-cycle remains the theorem applies
under synchronization. The argument may be iterated with a smaller T.

The checker uses one extra round of length two when affordable and
needed. A reflection first just permutes grid coordinates, and one
last relabels residues, so only pairs of other letters need testing.

## Examples beyond the earlier criterion

For k ≥ 4 take k distinct primes including 3 and 5, product g, and
n = 15g. Write a state as i + gh with 0 ≤ i < g and 0 ≤ h < 15.
Use reflections −x and 1−x. Let f send 3g to 0 and 5g to 8g,
fixing the rest, and include the swap of 1 and 1+g. The matching
periods are 3g and 5g. All prime labels of i are unchanged by f
and the swap.

Choose a simple k-cycle on the primes. For each nonedge p,q add
a permutation keeping h fixed and translating the low digit i
modulo p by h mod 3 and modulo q by h mod 5, preserving all other
prime residues. Each individual label passes. Exactly the pair p,q
fails for this permutation because the two components use opposite
axes. Thus G is the prescribed cycle.

These automata synchronize. Conjugating the swap by rotations lets
us permute the high digits independently in any low fibre by adjacent
swaps. For two states in distinct fibres set their high digits to
0 and 1. Each prime occurs in some nonedge. A power of its permutation
can translate just that prime of the second state by any amount,
using a multiple of the partner prime. The first state stays fixed.
Match the low digits one prime at a time, stopping once equal. Within
a fibre choose high digits 0 and 3 and translate the common low
digit to zero, obtaining 0 and 3g. Then f merges them. Repeating pair mergers reduces
the full image to a singleton.

In fact the second round certifies synchronization directly. The swap
breaks the labels modulo 9 and 25 by changing one cell in a block
where the original label used one axis. Thus T = g, d = g, D = 7g.
The swap followed by a nonedge permutation exchanges two unequal
label values within one block for each of its selected primes. For
a row label, the two affected rows now vary across columns while an
untouched column still varies across rows. The column case is
symmetric. All prime labels are eliminated.

## Verification and limits

Run 'python notes/check-four-cycle.py' and 'python notes/check-obstruction.py'
with Python 3. The first checks 65,536 binary functions on four binary
coordinates, all 32,768 labelled graphs on six vertices, and constructs
the actual transition tables of a 225,225-state five-cycle and a
17,325-state four-cycle. The five-cycle passes the graph test with
synchronization justified above. The four-cycle loses every vertex
in round two. The general checker accepts refine=False for the
unpruned graph. Pair reachability uses quadratic space; disable that
optional check with check_sync=False on large instances and supply
a separate synchronization argument when needed.

Run 'lean +leanprover/lean4:v4.33.1 notes/FourCycle.lean' for the
disjoint-context and binary-box lemmas. The Fourier reduction, graph
argument and automaton applications are paper proofs. The underlying
averaging method follows [Arnold and Steinberg](https://doi.org/10.1016/j.tcs.2006.02.003).
No priority claim is made. Surviving four-cycles are not counterexamples.
The unrestricted rank n−2 case and general conjecture remain open here.

