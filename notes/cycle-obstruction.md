# A cycle obstruction in arbitrary odd degree

Let a complete automaton on Z/n, n odd, contain two reflections with
offsets differing by a unit and a letter f of rank n−2. Other letters
are arbitrary. For a triple output see the [single-period proof](reflection-span.md).
Otherwise let x,y be its double outputs and z,w its missing outputs.
Set

    m = gcd(n,x−z,y−w),    l = gcd(n,x−w,y−z),    g = gcd(m,l).

Assume m,l incomparable. Comparable periods are already covered by
the single-period result for synchronizing automata. There is no
restriction here on the number or exponents of prime divisors of n.

## A test on the transition table

Within each block modulo g, call residues modulo m rows and residues
modulo l columns. A label passes if on each block it is a function
of just the row or just the column, with the choice allowed to vary
between blocks. For a divisor t call it allowed if it divides m or l
and for every letter u the label u(i) modulo t passes. The two
reflections automatically meet this test when t divides m or l.

Construct G with the allowed primes as vertices, joining p,q if pq
is allowed. This uses the transition table alone.

**Theorem 1.** If G is empty (no vertices), every nonempty proper
target expands by inverse image in at most n steps, without assuming
synchronization. If the automaton is synchronizing, the same conclusion
holds whenever G has no simple cycle of length at least four, even
one with chords. In either case the reset threshold is at most
1+n(n−2) = (n−1)². A cycle makes this test inconclusive.

A stronger target-wise conclusion is useful. For a synchronizing
automaton a target failing expansion in n steps must have an induced
cycle of length at least four in its own prime-power graph defined
below. The argument eliminates the need to analyze a second graph
of invariant frequencies.

## Proof

Write V_t for the complex columns factoring modulo t, and W = V_m + V_l
of dimension D = m+l−g. Within each block W consists of additive row
plus column functions, constant on the cells. Its orthogonal complement
is spanned by the translates of the indegree imbalance of f. This
is the [odd-order matching calculation](coprime-cover.md): two pairs
of roots of unity of odd order with equal sum have the same unordered
endpoints, because a nonzero midpoint determines the chord.

Suppose a proper nonempty indicator S does not expand within n.
We recall the [balanced-list argument](two-tests.md). After rescaling,
L consecutive offsets of one common sign cost at most L−1 letters
each (centred rotations for odd L, alternating reflections for even L).
Then S belongs to W, by testing f followed by n placements and averaging.
Also any list of words costing at most D whose pullbacks of S have
constant mean |S|/n under positive weights has all pullbacks in W.
Indeed all have weight |S| by averaging. If one lies outside W, then
among n−D placements some placed copy pairs nontrivially with the
imbalance: n−D consecutive shifts span the cyclic orbit by dimension,
and reversal preserves W. Prepending f and that placement to the
whole list gives nonzero gain with mean zero at total cost ≤ n.

Make a graph H on the prime powers dividing the Fourier orders of S,
joining two when some order is divisible by both. To see the effect
of one letter u, take D placements weighted by the coefficients of

    (1 + X + ... + X^(m−1)) (1 + X^g + ... + X^(l−g)).

They are all positive and after normalization give constant average,
since the polynomial kills all nonconstant frequencies of W. Prepend
u. The D original columns span the translates of the chosen orientation
of S by cyclic dimension. Fourier projection therefore gives, for
each order in S, a character of that order whose pullback by u lies
in W. On every rectangle its opposite pairs have equal sums. By
the chord argument all relabellings preserve this identity and cell
constancy. Thus the output residue for that order passes: each
binary indicator uses only one axis per block, since a change of
one summand forces both binary endpoints. Nonconstant indicators
of disjoint labels cannot use opposite axes since they would meet.
This works for every letter. Every vertex of H projects to a vertex
of G by taking its base prime. This proves the empty-graph assertion.

An induced cycle of length ≥ 4 in H cannot repeat a base prime:
two powers of that prime are adjacent and have nested closed
neighbourhoods, which would give a chord. Its projection is thus a
simple cycle of G, possibly with chords. Suppose H has no induced
cycle of length ≥ 4.

**Positive averaging on a chordal graph.** A finite graph without
such cycles admits successive removal of vertices with clique
neighbourhoods. For completeness, a noncomplete such graph has two
nonadjacent such vertices by induction. In a disconnected graph use
two components. Otherwise take a minimal separator between two
nonadjacent vertices. Every separator vertex has a neighbour in
both endpoint components by minimality. Two nonadjacent separator
vertices would give an induced cycle via shortest paths through
the two components. The separator is therefore a clique. Apply
induction to each endpoint component together with the separator,
taking a vertex outside the separator (immediate in a complete
subgraph). It has no further neighbours in the full graph.

By nesting we may always remove a highest remaining power of some
prime: if a lower vertex has clique neighbourhood, its higher powers
do as well. Call t admitted if all its prime-power factors form a
clique in H, including 1 for the empty clique. Every admitted t
divides m or l, since otherwise one or two factors would already
violate the definition of H. Let U be the sum of V_t over admitted
orders, d its dimension.

Reverse the removals. When restoring a power of prime p, let T be
the lcm of the vertex and its restored neighbours. The newly admitted
orders are exactly the divisors of T not dividing e = T/p. The old
dimension is at least e since the neighbours form a clique and
include all lower powers. Starting with polynomial 1, multiply by

    1 + X^e + ... + X^((p−1)e).

This kills exactly the new roots and adds T−e to both degree and
dimension, without gaps in the positive coefficients. The final d
coefficients give a balanced list of d placements. They span the
translates of the chosen orientation since S belongs to U.

Prefix by any word of length ≤ D−d+1. The length rule and character
argument now put the pullbacks of all of U in W: on any clique all
nonconstant output labels use the same axis on each block because
each pair occurs jointly in some Fourier order. Their combined residue
therefore passes. The spans of pullbacks through successive lengths
start in dimension d and stay within dimension D for D−d+1 rounds.
Equality at consecutive rounds gives a space E invariant under all
letters with S in U ⊆ E ⊆ W.

**An injectivity shortcut.** Pullback by f is injective on W. A
column in its kernel is supported on the two missing states. In
each block both axis lengths m/g and l/g are odd and at least
three. There is a row and a column disjoint from this support.
The additive rectangle identity with that row and column makes
every entry zero.

Consequently the pullback acts bijectively on E. Every column in E
takes equal values at two distinct states merged by f, since it is
itself a pullback. Equality on all columns of E defines a nontrivial
congruence by invariance. It is not universal since S is nonconstant.
Rotation invariance makes it reduction modulo a proper divisor t of
n. For a synchronizing automaton the induced target on the quotient
expands within 2t−2 ≤ n by the [quotient argument](reflection-span.md),
and equal block sizes lift the gain. This contradiction proves the
target-wise assertion. Starting at a collision output gives the
stated reset bound.

## An unbounded family

For every odd g ≥ 3 set n = 15g. Use the reflections −i and 1−i.
Let f send 3g to 0 and 5g to 8g, swap 1 and 2, and fix every other
state. Then m = 3g, l = 5g. On the block of 1 modulo g the identity
is changed at exactly one cell. For each prime dividing m or l the
identity label passes, whereas the change by one breaks the
rectangle identity modulo that prime on a rectangle through that
cell. Thus G is empty. The three letters alone synchronize and
the conclusion survives arbitrary extra letters.

## A counting consequence for fixed indegrees

Fix the two double and two missing outputs with incomparable m,l.
Choose f uniformly by shuffling this fixed multiset of outputs across
the n inputs. The estimates apply with any further letters, even if
chosen after f. Write h for the number of distinct prime divisors of n.

**Theorem 2.** The probability that G is nonempty is at most
h (9/10)^n. The probability of a synchronizing automaton with any
target failing expansion within n is at most

    4 binom(h,4) 30^(−n).

The latter is a joint probability, not conditional on synchronization.
It also bounds the probability of a synchronizing counterexample to
the square bound in this model.

Indeed, a passing prime label has at most 2^g p^(n/3) possible
assignments since each block uses at most max(m/g,l/g) entries,
and min(n/m,n/l) ≥ 3. Also g ≤ n/15 by coprimality of the two
incomparable odd axis lengths. For p dividing m or l the output
counts modulo p are balanced. The number of equiprobable assignments
is at least (p!)^(n/p) by putting one of each label in each successive
group of p positions. Pairing factors gives p! ≥ p^(p/2), so the
probability is at most (2^(1/15) 3^(−1/6))^n < (9/10)^n.

For four specified passing primes with product t ≥ 1155, the joint
label has at most 2^(4g) t^(n/3) possible assignments, by independently
choosing the four axis patterns. They are sampled uniformly among
assignments with the prescribed joint counts. Writing b = n/t,
the balanced count is n!/(b!)^t. Each of the four primes divides m or l. Hence x,y coinciding modulo
t would force all four exceptional labels to coincide by the two
matchings, and the same holds for z,w. Otherwise the two increased
labels are distinct and so are the two decreased labels. After
cancellations the number of assignments is therefore at least one
quarter of the balanced count, since each remaining transfer costs
a factor (b+1)/b ≤ 2.

The balanced count is at least (t!)^(n/t) ≥ (t/3)^n by the elementary
factorial bound (integrate log from 1 to t). Thus the probability
for a fixed four is at most

    4 (3 · 2^(4/15) / t^(2/3))^n < 4 · 30^(−n),

using 2^(4/15) < 11/9 and 110³ < 1155². Union bounds prove both
claims. No independence between the four label tests is assumed. Since the
empty graph itself guarantees synchronization, dividing the joint
bound by 1 − h(9/10)^n also gives a conditional upper bound whenever
this denominator is positive.

## Checks and scope

Run 'python notes/check-obstruction.py'. The function certify accepts
two offsets and a list of additional transition tables. It tests the
graph and optionally checks synchronization by reverse search on
pairs when needed. The regression covers eight family members up to
255,255 states, two nonempty-graph cases with different synchronization
outcomes, all 1,024 labelled graphs on five vertices and 300 fixed-seed
shuffles. It checks 1,744 joint reductions through degree 61. Sampling does not establish the probability inequalities.
Run 'lean +leanprover/lean4:v4.33.1 notes/CycleObstruction.lean' for
the clean-row identity over integers, the collision implication given
surjectivity, and numerical inequalities. The structural and counting
proofs are on paper.

This uses the averaging method of [Arnold and Steinberg](https://doi.org/10.1016/j.tcs.2006.02.003)
and the [prime-power graph construction](three-primes.md). For a
different random model, independent uniform letters, see
[Chapuy and Perarnau](https://arxiv.org/abs/2207.14108).
No priority claim is made. The obstruction is necessary only: finding
a cycle in G does not exhibit a bad target. The unrestricted odd-degree
rank n−2 case, even degrees and the general conjecture remain open
in this argument.

