# Intersecting grid constraints for two reflections

Let a complete synchronizing automaton on Z/n, n odd and greater than
one, contain two reflections with offsets differing by a unit. For
each letter f take the indegrees minus one, h_f. A divisor d > 1 of
n is active if some h_f has a nonzero Fourier coefficient of order d.
Because the data are rational, all primitive frequencies of that
order then occur for this letter. Treat 1 as inactive.

**Theorem.** Suppose the active divisors are closed under taking
multiples among divisors of n.

* For n with at most two distinct prime factors, every nonempty proper
  target expands by inverse image within n letters.
* The same holds with three distinct prime factors if each minimal
  active order involves at most two distinct primes.

Exponents are unrestricted. In either case the reset threshold is at
most (n-1)^2: take a one-letter inverse collision, then grow at most
n-2 more times. A singular letter exists by synchronization.

There is no condition on ranks or on which letters supply different
active orders. In particular the result for two primes allows any
nonempty upward closed set of mixed orders with **both prime orders
inactive**. The key point is that several simultaneous grid tests
lift the same labels. Once the resulting invariant space is inside
the actual inactive spectrum, all letters preserve its column sums.
No count of exceptional outputs of a chosen letter is needed.

## The inactive space as an intersection

Write V_t for columns depending only on residues modulo t. Let W
be the complex span of the inactive characters and D its dimension.
Thus W is orthogonal to all translates of all h_f. It contains the
constants, and D<n. For each minimal active order impose one test:

    p^i         : V_(n/p^(a-i+1))
    p^i q^j     : V_(n/p^(a-i+1)) + V_(n/q^(b-j+1))

where p^a and q^b are the full prime powers in n. The intersection
is exactly W. Indeed the displayed test excludes precisely the
characters whose order is a multiple of the indicated order.
Each space in the intersection has a character basis.

For V_M+V_L, group the residues modulo M,L by their common residue
modulo gcd(M,L). Within a group all row and column combinations
exist by the Chinese remainder theorem. Membership is constancy on
each cell and vanishing of all alternating rectangle sums: the
latter is equivalent to an additive row plus column representation
by fixing one reference row and column. This includes single-space
tests by taking M=L.

## A length rule

Rescale the offset difference to one. For each K there are K
consecutive offsets of a common sign at length at most K-1.
Use rotations in both directions for odd K and alternating
reflections for even K. Words act in reading order, and u* denotes
pullback by u.

Suppose a nonempty proper S has no expansion within n. Its indicator
lies in W: place it at n offsets and prepend a letter. The gains sum
to zero, hence all vanish, for every letter. Reversal preserves W.

More generally, take any list of words of lengths at most D whose
pullbacks of S average to the constant |S|/n with strictly positive
weights. Each pullback has weight |S| since none expands. Each must
also lie in W. Otherwise choose a letter whose translated imbalance
pairs nontrivially with one pullback. Already n-D consecutive offsets
of either common sign suffice to find such a pairing: on the supported
frequencies of this letter the consecutive evaluations have full
rank by Vandermonde, and reversal preserves its frequency set.
Prepend this letter followed by the chosen placement to the entire
list. One gain is nonzero and their weighted mean is zero, forcing
expansion within D+(n-D) steps.

## Completing the target labels

Use the graph construction of the [three-prime note](three-primes.md).
From the Fourier orders occurring in the indicator of S, take as
vertices all positive prime powers dividing those orders. Join two
vertices if some occurring order is divisible by both. A divisor
is admitted if all its prime-power divisors are vertices forming a
clique. Include 1. Every admitted order is inactive: a minimal active
divisor would require a vertex or a pair that cannot occur. Thus
the sum U of V_t over admitted t satisfies

    1_S in U,    U contained in W,    d = dim U <= D.

For any word u, if the pullbacks of the occurring characters all
belong to W, then u*U is contained in W. To see this, work separately
in each grid test. A character of order t distinguishes the output
residues modulo t. On a rectangle two pairs of its pulled-back values
have the same sum. This determines the same unordered pair on both
sides: a noncentral chord midpoint determines the endpoints on the
unit circle, and odd order excludes antipodes. Hence arbitrary
relabellings, including all residue indicators, still pass the test.

On each grid block the output residue therefore depends on at most
one axis. A binary additive array with a nonzero row difference is
constant along rows, since that difference forces both binary
endpoints in every column and hence the column term is constant.
Disjoint nonconstant label indicators cannot use opposite axes.
For an admitted t, the maximal prime-power labels of t are available
individually and every pair is available jointly from an occurring
character. All nonconstant labels thus use the same axis in this
block. Their tuple determines the residue modulo t. This proves the
claim on each block, hence in the intersection.

## An exact positive average

For completeness the graph admits successive deletions of chain tops
with clique neighbourhoods. Each prime gives one chain with downward
closed cross edges. With three nonempty chains compare two tops X,Y
by the highest exponent each sees on the third chain, allowing zero.
If X sees no higher than Y, the neighbours of X on the second and
third chains form a clique by downward closure from Y. Lower members
of X's chain are joined to all these neighbours as well. Otherwise
choose Y. With fewer chains any top works. Deletion preserves these
properties.

Construct a polynomial with positive coefficients on 0 through d-1
annihilating all nontrivial roots of admitted orders. Start with 1
on the empty graph and restore deleted vertices in reverse. When
restoring a power of p, let e be the lcm of its neighbours (1 if
empty). The new orders are exactly the divisors of pe not dividing
e. This adds pe-e characters. The previous dimension was at least
e because e was admitted. Multiply by

    1 + X^e + ... + X^((p-1)e).

This kills the new roots and the coefficient intervals leave no gaps.

Weight d consecutive placements by the normalized coefficients.
Their pullbacks average to |S|/n and span all occurring characters:
the number of frequencies is at most d, consecutive evaluations
give full rank, and the real indicator has symmetric support.
Prepending any u of length at most D-d+1 preserves the average and
costs at most D overall. The length rule and label completion imply

    u*U contained in W for all |u| <= D-d+1.

The cumulative spans of these spaces start at dimension d and
cannot grow strictly for D-d+1 rounds inside W. Equality gives a
space E containing U inside W invariant under every letter pullback.
For F in E the change of column sum under f is the pairing with
h_f, hence zero. Thus every word preserves the sum of 1_S. A reset
gives sum zero or n, a contradiction.

## Scope and checks

The averaging background is [Arnold and Steinberg](https://doi.org/10.1016/j.tcs.2006.02.003).
The graph, chord observation and polynomial are from the earlier
[rank n-2 argument](three-primes.md). Here all minimal active
obstructions are imposed together, and orthogonality finishes the
proof because the intersection uses every letter. No priority claim
or proof-assistant verification is intended.

Run [the checker](check-grid-closure.py) under Python 3.10+.
It tests the coefficient construction on 489 graphs for 3,5,7
with chain heights zero through two. It also constructs reflections
-x,1-x and one singular letter from the coefficients of the product
of (1-X^m) for each listed m. Map the negative positions in ascending
order to positive positions in ascending order with the specified
swap of list entries (numbered from one), fixing all other inputs.

| n | periods m | swap | singular rank | active orders | maximum pair distance |
|---|---|---|---|---|---|
| 15 | 3,5 | none | 13 | 15 | 14 |
| 105 | 3,5,7 | first two | 101 | 15,21,35,105 | 135 |
| 225 | 9,15,25 | second and third | 221 | 45,75,225 | 246 |

Only at 15 add the transposition of states 0 and 1. The program
checks exact Fourier energies and synchronization by pair BFS.
At 15 it also computes the shortest expansion times of all 32766
nonempty proper targets, with maximum eight. Pair distance measures
forward merging of two states and need not be bounded by n.

An active order with an inactive multiple creates a gap in the
intersection argument. A minimal active order involving three
primes needs more than a pair test. Neither case is settled by this
proof, and the general conjecture remains open here.
