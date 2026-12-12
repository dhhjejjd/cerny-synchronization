# Three odd prime divisors and a letter of rank n−2

**Theorem.** Let n = p^a q^b r^c for distinct odd primes and positive
exponents. Suppose a synchronizing complete automaton on Z/n has two
reflection letters whose offsets differ by a unit, and a letter f of
rank n−2. All further letters are arbitrary. Every nonempty proper
target expands by inverse image in at most n steps. Consequently the
reset threshold is at most (n−1)².

The [two-prime argument](staircase.md) used a linear ordering of the
maximal frequency orders. Here we complete the set of orders using
pairwise information. This works because an output label, tested on
a rectangle, cannot depend on two different axes. A second use of
the same completion rule identifies the rows for the final count.

## Reduction

Write V_t for complex columns factoring modulo t, and u* for pullback
by the word u, acting on states from left to right. For a triple
output use the [single-period theorem](reflection-span.md). Otherwise
let x,y be the double outputs and z,w the missing outputs. Put

    m = gcd(n,x−z,y−w),    l = gcd(n,x−w,y−z).

By the [two-test theorem](two-tests.md) and its reductions we may
assume m,l incomparable and lcm(m,l) = n. With h the indegree of f
minus one, the orthogonal complement of its cyclic shifts is

    W = V_m + V_l,     D = dim W = m+l−gcd(m,l) < n.

Indeed, the vanishing Fourier orders are the divisors of m or l.
Two pairs of odd-order roots of unity with equal sum coincide as
multisets: no pair is antipodal, and a nonzero midpoint determines
the endpoints of its chord. This gives exactly the two matchings.

We use the following length rule from the [two-test proof](two-tests.md).
Assume a nonempty proper binary target S does not expand within n.
Then S belongs to W. Moreover, if a list of words of cost at most D
has pullbacks of S averaging to the constant |S|/n with strictly
positive weights, every pullback belongs to W.

For clarity, rescale so the reflection offsets differ by one. For L
consecutive offsets of a common sign costing at most L−1, use centred
rotations when L is odd, alternating reflections when L is even.
The n placements following f give gains of mean zero, proving S in W.
For the list, all pullbacks have weight |S| by averaging. If one is
outside W, n−D consecutive placements suffice to obtain a nonzero
correlation with h, since that many consecutive shifts span its cyclic
space and reversal preserves the space. Prefixing f and the selected
placement gives nonzero gain for one entry and average zero at cost
at most n, a contradiction.

## A graph of prime powers

For a collection of orders dividing n, use as vertices all positive
prime powers dividing at least one order. Two vertices are adjacent
when some order is divisible by both. Each prime gives a chain, a
clique of consecutive powers starting at exponent one. Cross edges
are downward closed in both exponents. A divisor t is **admitted**
if its prime-power factors are present and form a clique, including
the empty clique for 1. It suffices to check its largest power of
each prime. All divisors of an admitted order are admitted.

Two facts will be useful.

**Completion of labels.** Suppose for every order in the collection,
the pullback under u of a character of that order lies in a grid
space V_M + V_L. Then u*V_t lies there for every admitted t.

In each block modulo gcd(M,L), a grid column is constant on cells
and additive in row and column. Equivalently, all alternating rectangle
sums vanish in addition to cell constancy. The chord observation above
shows that if the pullback of a character is in the grid, applying
any function to its labels preserves these equalities: the two
opposite pairs on each rectangle have identical label multisets.
Thus all functions of the output residue for that order are allowed.

Within a block the residue itself then depends on at most one axis.
Indeed, a binary additive indicator depends on just one axis since
a change in one summand forces the two endpoints. Two nonconstant
indicators of disjoint labels cannot use opposite axes since their
supports would meet. For an admitted t, every pair of prime-power
labels is available jointly from some original order. Thus all
nonconstant components use the same axis on that block. The Chinese
remainder theorem gives the claim for the entire label modulo t.

**Choosing a top vertex.** Among the tops of any two nonempty chains,
at least one has its neighbours forming a clique. For tops X and Y,
compare the largest exponents v and w they see on the third chain,
using zero for no neighbour. If v ≤ w, all neighbours of X on the
second chain are joined to all its neighbours on the third chain
by downward closure from Y. Lower vertices on the first chain are
automatically joined to both sets. Thus X works. If w ≤ v, Y works.
With fewer chains the same statement is immediate. Removing such
a top preserves the chain and closure conditions.

## Exact length of a positive average

Apply the graph construction to the Fourier orders present in S.
Every admitted t divides m or l: otherwise two of its prime-power
factors would witness failure of divisibility by m and by l, yet
would have to occur jointly in an original order. If the witnesses
coincide even the single vertex is impossible. Let U be the sum of
V_t for admitted t and d its dimension, so U is contained in W.

We construct a polynomial of degree d−1 with every coefficient
positive, vanishing on every nontrivial root of admitted order.
Start with 1 for the empty graph. Delete a top with clique neighbours,
solve recursively, and put that vertex back. Let t be the lcm of
the vertex and its neighbours, with the vertex a power of prime s.
The newly admitted orders are precisely the divisors of t not dividing
e = t/s. Thus the dimension increases by t−e, by counting roots.
The old dimension is at least e since e was already admitted. Multiply
the old polynomial by

    1 + X^e + X^(2e) + ... + X^((s−1)e).

This kills the new roots, increases the degree by t−e, and leaves
no gaps because the old coefficient interval had length at least e.
This finishes the induction.

Weight d consecutive placements by the normalized coefficients.
They average S to its constant mean. They span all translates of
the common orientation of S by cyclic dimension, since their orbit
span has dimension at most d. In particular they span a character
of each original order by Fourier projection; reversal does not
change the orders.

Prefix this list by any word u of length ≤ D−d+1. The length rule and
completion of labels give u*U contained in W. The spaces spanned by
all such pullbacks up to successive lengths start at dimension d and
stay within dimension D for D−d+1 steps. Equality at consecutive
steps gives a space E invariant under all letters, with U ⊆ E ⊆ W.

The generating rotation has simple spectrum, so E is spanned by
characters. Their orders have lcm n. Otherwise the columns of E
identify exactly the classes modulo a proper divisor e, and invariance
makes this a congruence. On the synchronizing quotient the target
induced by S expands in at most 2e−2 steps by the
[averaging argument](reflection-span.md). Equal block sizes lift the
gain, a contradiction.

## The second graph and a unique row count

Now use the orders of E, not just those of S. Because m and l are
incomparable with lcm n, we can choose two distinct full prime powers
P dividing m but not l, and Q dividing l but not m. Both occur as
vertices by the lcm property. By the top-vertex fact one of these
two has clique neighbours. Name it P, interchanging the matchings
and z,w if necessary. Write p for its prime.

Let t be the lcm of P and its neighbours. It is admitted and divides
m, since any order containing P must divide m. All orders of E
containing P divide t, and all others divide n/p. Consequently

    E ⊆ V_t + V_(n/p).

Invariance and completion of labels for f in this new grid give

    f*V_t ⊆ V_t + V_(n/p),    f*V_Q ⊆ V_t + V_(n/p).

There are p rows and B = n/t columns in each block, one state per
cell; rows are residues modulo t. Here p and B are coprime, and
B ≥ 3 since Q does not divide t. Each output row receives exactly
B inputs because t divides m. The label modulo t uses one axis per
source block. Counting preimages of a label gives B = iB + jp for
nonnegative integers i,j, forcing i = 1 and j = 0. Hence f permutes
the rows.

Take C to indicate residue x modulo Q. Row counts of C are zero or
H = n/lcm(t,Q), with B/H = Q/gcd(t,Q) ≥ 3. Among the exceptional
outputs just x and w are in C: the two pairs agree internally
modulo Q, and coincidence would force Q to divide m. The rows of
x,z and y,w are distinct, since coincidence would force P to divide
l. Up to the row permutation, the pullback f*C therefore changes
two counts H into H+1 and H−1. Exactly one row has count H+1.

This count is strictly between zero and B. A binary additive grid
column with such a row must use the column axis on that block, so
the count occurs a multiple of p times. This contradicts the unique
occurrence and proves expansion. One initial collision step and at
most n−2 further expansions give 1+n(n−2) = (n−1)².

## Checks and limits

Run 'python notes/check-three-primes.py'. It tests all 489 downward
closed graphs on the three prime chains 3,5,7 with each chain length
between zero and two, including 216 with all lengths two. It checks
2,493 deletion steps, coefficient positivity, dimensions and exact
residue sums. It also tests 216 refined row-count configurations.

For n = 11025 = 3² 5² 7² take reflections −x and 1−x. Let f send
315 to 0 and 3675 to 3990, swap 1 and 2 and fix all remaining points.
Its matching periods are 315 and 3675. For the union of residue 0
modulo 315 and residue 1 modulo 3675, the word f, rotation by 1, f,
rotation by −2 expands 38 states to 39 in eight letters. This local
witness also holds if the swap (0 1) is added separately to guarantee
synchronization by generation of all permutations.

Run 'lean +leanprover/lean4:v4.33.1 notes/ThreePrimes.lean' for the
top comparison and arithmetic checks, with 'notes/Staircase.lean'
for the dimension budget and row equation. The graph construction,
Fourier and automaton arguments are paper proofs. These finite checks
are not an exhaustive test of automata.

The averaging method follows [Arnold and Steinberg](https://doi.org/10.1016/j.tcs.2006.02.003).
See [Volkov's survey](https://arxiv.org/abs/2508.15655) for background.
No priority claim is made. With four chains the top comparison no
longer follows from one pair of exponents. The argument does not
settle arbitrary odd degree, even degrees or the general conjecture.

A precise limit of the graph lemma is the four-cycle on singleton
chains 3,5,7,11, generated by orders 21,33,35,55. Each order divides
231 or 385, but no vertex has clique neighbours. This is a graph-level
obstruction only. It does not assert that such a graph arises from
a nonexpanding target.
