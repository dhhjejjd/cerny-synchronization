# Four distinct odd primes: eliminating the four-cycle

**Theorem.** Let n be the product of four distinct odd primes. A
synchronizing complete automaton on Z/n containing two reflection
letters with offsets differing by a unit and a letter f of rank n−2
has reset threshold at most (n−1)². Every nonempty proper target
expands by inverse image in at most n steps. Other letters are
arbitrary.

Together with the [prime-power](prime-power.md), [two-prime](staircase.md)
and [three-prime](three-primes.md) results this gives the square bound
under the stated letter hypotheses for odd n with at most four prime
factors counted with multiplicity. This note does not allow arbitrary
exponents on four distinct primes.

## Setup and length rule

Use the notation and [label lemma](three-primes.md) of the three-prime
proof. Write V_t for columns factoring modulo t, and u* for pullback
by the word u. A triple output is covered by the
[single-period criterion](reflection-span.md). Otherwise f has double
outputs x,y and missing outputs z,w. Set

    m = gcd(n,x−z,y−w),    l = gcd(n,x−w,y−z).

The [two-test theorem](two-tests.md) and earlier reductions let us
assume m,l incomparable with lcm n. The orthogonal complement of
the shifts of the indegree imbalance h is W = V_m + V_l, of dimension
D = m+l−gcd(m,l). This follows by matching pairs of odd-order roots
of unity with the same sum.

Assume a target S does not expand within n steps. Then S belongs to
W. A list of words of length at most D with strictly positive weights
whose pullbacks of S average to its constant mean has every pullback
in W. Indeed all weights of the pulled-back sets must equal |S|.
If a column lies outside W, a placement of cost at most n−D−1 gives
a nonzero correlation with h. Prefixing f and that placement gives
a nonzero gain with average zero, a contradiction. Here L consecutive
offsets of one sign are available at cost ≤ L−1 after rescaling the
offset difference to one. For odd L use rotations and for even L
alternating reflections. Any n−D consecutive shifts of h span its
orbit space by cyclic dimension. The same argument using all n
placements after f proves S belongs to W.

Associate a graph to any collection of Fourier orders: take their
prime divisors as vertices and join two if they divide one order
together. Since all relevant orders divide m or l, a prime p dividing
only m and a prime q dividing only l cannot be adjacent.

## The four-cycle obstruction

Consider a collection as above with one character of each order
pulling back under f into W. We show that its graph cannot be a
four-cycle. Otherwise label the remaining primes r,s. The edges must
be pr, ps, qr, qs, since pq is absent. Both r and s divide both
periods, so m = prs and l = qrs.

In a block of fixed residues modulo r and s we have p rows and q
columns, with one state per cell. A function in W is additive in
row and column within each block. For each edge the joint output
residue under f depends on at most one axis per block. To recall why,
on a rectangle the opposite character pairs have equal sums. A
nonzero midpoint determines the chord, and odd order excludes
antipodal pairs. Hence the opposite label multisets coincide, and
any function of the labels is additive. A binary indicator can only
use one axis, and disjoint nonconstant indicators cannot use opposite
axes. This proves the assertion for each edge and its endpoints.

In each input block mark each of the four output residues as constant,
row-dependent or column-dependent. Both nonconstant directions must
occur: otherwise some output would have at least min(p,q) ≥ 3
preimages, whereas f has maximum indegree two. Opposite directions
are forbidden across every edge. Thus the two varying residues
are precisely one of the opposite pairs, with the other pair constant.

* If p and q vary, they use opposite axes and r,s are constant.
  Each varying function must be injective on its axis. A repeated
  value would give a collision for every index on the other axis,
  hence at least three disjoint collisions, exceeding the rank
  defect two. The block therefore contributes exactly one input
  to every output residue modulo pq.
* If r and s vary, the block contributes all pq inputs to a single
  residue modulo pq.

Consequently all counts of inputs by output residue modulo pq are
congruent modulo pq. In fact these counts are rs each before adding
the imbalance. The four exceptional outputs have distinct residues
modulo pq: they form a rectangle in one fixed r,s block, since x,z
and y,w agree modulo m and x,w and y,z agree modulo l. Thus one
count is rs+1 and an unaffected count is rs (pq > 4). This contradicts
the congruence.

## Applying the obstruction twice

**The target graph.** We must justify the hypothesis on f before
using the obstruction. Take D consecutive placements weighted by
the coefficients in increasing order of

    (1 + X + ... + X^(m−1)) (1 + X^g + ... + X^(l−g)),   g = gcd(m,l).

All coefficients are positive, and the polynomial vanishes at every
nontrivial order dividing m or l. Normalize the weights. The placements
span all translates of the chosen orientation of S by cyclic dimension,
since S belongs to W. Prepending f costs at most D including placement
and preserves the constant average. The length rule puts all these
pullbacks in W. Fourier projection gives the required character of
each order. Thus the graph of S is not a four-cycle.

A graph on at most four vertices other than a four-cycle admits
successive deletion of vertices whose neighbours form a clique.
Indeed, at the endpoints of a nonedge at least one works unless both
see the other two vertices and those are nonadjacent, exactly the
four-cycle. Complete graphs are immediate.

For clarity, let U be the sum of V_t over products of vertices of
cliques, including 1, and d its dimension. Every clique product
divides m or l, so U is contained in W. Reverse the deletion order
to build a positive polynomial starting at 1. When restoring a prime
v with neighbour product e among the vertices already restored,
multiply by 1 + X^e + ... + X^((v−1)e). The newly admitted roots are
exactly those of order dividing ve but not e. The dimension rises by
ve−e and the old dimension is at least e, so no gaps appear. This
gives d positive coefficients averaging d placements to the constant
mean. These placements span the translates of the chosen orientation.

Prefix by any word u of length ≤ D−d+1. The length rule and Fourier
projection give the pullbacks of one character of each target order
in W. The label argument above works for u as well. On a clique
all nonconstant output components use the same axis in each block,
so every function of the joint label belongs to W after pullback.
Thus u*U is contained in W.

Spanning these images through consecutive word lengths starts at
dimension d and stays within D for D−d+1 steps. Stabilization gives
an invariant space E between U and W. The generating rotation has
simple spectrum, so E is spanned by characters. Their orders have
lcm n: otherwise their common period defines a proper congruence by
invariance. The induced target expands on the synchronizing quotient
of size e within 2e−2 ≤ n steps by the
[averaging argument](reflection-span.md), and equal block sizes lift
the gain.

**The invariant graph.** The graph of the orders of E contains all
four vertices. Invariance under f gives the hypothesis of the
four-cycle obstruction directly. Hence one endpoint of the missing
edge pq has clique neighbours. Call it p, exchanging the two matchings
if necessary. Let t be p times the product of its neighbours. Then
t divides m, q does not divide t, and

    E ⊆ V_t + V_(n/p).

Indeed each order containing p divides t. In this new grid, completion
of labels for the clique and the vertex q gives f*V_t and f*V_q in
the grid space. There are p rows and B = n/t columns per block.
Each row receives B inputs because t divides m. Each output row label
uses one axis per input block, so B = iB + jp for nonnegative integers
i,j. Since p and B are coprime, i = 1 and j = 0. Thus f permutes rows.

The indicator of residue x modulo q has H = B/q ones per row.
Among the exceptional points only x,w have this residue. The affected
rows are distinct because t contains p. The pullback therefore has
exactly one row of count H+1 and one of count H−1. Since H+1 is
strictly between zero and B, it must occur a multiple of p times:
a binary additive column with such a count uses the column axis
throughout its block. This contradiction proves expansion. One initial
collision step and at most n−2 further expansions give the square bound.

## A binary four-cycle and checks

For n = 1155 use primes 3,5,7,11. Write a,b,c,d for signs equal to
+1 at residue zero of the respective prime and −1 elsewhere. Then

    S = (2 + (a+b)c + (a−b)d)/4

is binary, since exactly one of a+b and a−b is nonzero. The four
pair interactions are genuine. Take reflections −x and 1−x. Let f
send 231 to 0, 385 to 616, interchange 1 and 2 and fix the rest.
Its matching periods are 231 and 385. The script verifies the four
edges by mixed finite differences. It finds that f, rotation by 1,
f, rotation by 2 expands 707 states to 708 in eight letters. This
witness works also on adding the transposition (0 1) separately to
ensure synchronization. No minimality claim is made.

Run 'python notes/check-four-primes.py'. It checks all 113 graphs on
subsets of these four labelled vertices, the 246 graph/nonedge pairs,
positive averages for all 110 non-cycle graphs, and the example.
Run 'lean +leanprover/lean4:v4.33.1 notes/FourPrimes.lean' for the
nonedge classification, orientation dichotomy and modular contradiction.
The structural proof is on paper. The finite checks do not enumerate
all automata.

The averaging method follows [Arnold and Steinberg](https://doi.org/10.1016/j.tcs.2006.02.003).
The preceding graph construction is in the [three-prime note](three-primes.md).
No priority claim is made. Extra prime-power levels or a fifth prime
can introduce coordinates not controlled by the four edge labels.
The general conjecture remains unresolved here.
