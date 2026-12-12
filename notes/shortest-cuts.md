# Cut spaces of shortest reset words

Let a complete synchronizing automaton have n ≥ 2 states. Work on
the rational sum-zero hyperplane V of dimension d=n−1, with a map
f acting by e_x ↦ e_(f(x)) before restriction. Reset means zero on V.
No assumptions on alphabet, former rank or symmetry are imposed.

## The proposed certificate

For a shortest reset of length L, let P_i be its prefix operator
through position i, S_i the prefix image, and T_i the remaining
suffix operator. Then T_i P_i = 0. For every i < j and every word
v of length less than j−i we have

    T_j M_v P_i ≠ 0.                                    (1)

Otherwise replacing the interval shortens the reset. Empty v alone
implies distinct prefix images. It is much weaker than (1).

The matrices P_0 through P_(L−1) cannot in general be independent.
The first letter cannot be a permutation, so all nonempty prefixes
kill a common nonzero vector. Including identity gives dimension at
most 1+d(d−1). The same bound holds for suffixes by the common proper
image of the final letter. Both proposals fail when L=d² and d>1.

For each internal cut put

    U_i = im P_i,   B_i = row T_i,   A_i = U_i ⊗ B_i ⊆ End(V).

Here x ⊗ y sends z to y(z)x. The vectors in U_i are sum-zero columns
supported on S_i. The covectors in B_i are functions constant on the
suffix fibres, modulo constants. Every operator in A_i has trace zero.

**Question (answered negatively by the [delay construction](delay-obstruction.md)).** Does each automaton admit a shortest reset satisfying

    dim sum_(i in I) A_i ≥ |I|                           (2)

for every subset I of internal cuts? By [Rado's theorem](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/F01356CBECD75DDB09C199FBCF127380/S0008414X00042735a.pdf)
applied to rank-one bases, this is equivalent to an independent
rank-one representative per cut. Then L−1 ≤ d²−1. Another sufficient
test takes im P_i ⊗ row T_(i+1) for 0 ≤ i < L in the full d²-space.

**Necessary condition for failure.** A minimal deficient I in (2)
has span of dimension |I|−1, unchanged on dropping any one cut.
For any pair x,y separated by the suffix at i in I, put cliques on
S_j for all other j in I whose suffix separates x,y. Then S_i must
lie in one connected component. Indeed evaluate the equal spans on
e_x−e_y. The contribution of a separating cut is exactly its U_j
and otherwise zero. The remaining sum has coordinate sum zero on
every component, proving the assertion.

## An explicit basis on the equality family

Fix a cyclic ordering. Suppose all internal S_i are distinct proper
cyclic intervals of size at least two, and the first omitted point
b after each interval is a singleton suffix fibre. For an interval
starting at s take

    (e_s − e_(s+1)) ⊗ e_b^* restricted to V.

All n(n−2) operators over all such intervals form a trace-zero basis.
Group a dependence by s with covectors y_s. The cyclic differences
have only the relation with all coefficients equal, so evaluating
on any vector shows all y_s agree. Each y_s has a representative
vanishing at s and s+1. Thus the common covector has equal values
at every adjacent pair and is zero modulo constants. Each group is
independent since its coordinate functionals omit s. Finally
n(n−2)=d²−1.

In the classical Černý family let a rotate forward by one and b send
n−1 to zero, fixing the rest. The classical shortest word
b(a^(n−1)b)^(n−2) exhibits all these intervals. Right after a merge
the image is [0,k−1] for k from n−1 down to 2. The next n−1 rotations
give all translates. Each full remaining round rotates backwards one
step and merges only the first two points of the current interval.
Thus the remaining suffix collapses exactly the interval and leaves
the exterior fibres singleton. Intervening rotations transport these
fibres with the image. This proves (2) on the family.

## A four-letter exponential obstruction

**Proposition.** For k ≥ 3 there is a strongly connected complete
four-letter automaton on 2k states of reset threshold four with a
reset word of length 2^(k−1)+1 that fails to reset after deletion of
any one nonempty contiguous interval. Its internal cut span has
dimension at most k(2k−1)−1.

Use states (i,b) with i modulo k and b a bit.

* A sends (i,b) to (i+b,0).
* R sends (i,b) to (i−1,b).
* F acts as R and toggles the bit on the move from position 0 to k−1.
* D sends (i,b) to (0,b XOR t_i), where t = 100...0.

F is a cycle of length 2k. The word D A F A resets: the first two
letters leave (0,0),(1,0), then F gives (k−1,1),(0,0). To rule out
shorter resets strip initial and final permutations. Only A and D
remain possible at the ends. D followed by A or D leaves a pair.
A followed by A or D leaves the all-zero transversal or the D-pair.
For three nonpermutations the additional case D A D separates the
first two positions and D A A leaves both. With permutation middle,
the D-pair moves to both bits of one position, which neither end
letter merges. The all-zero transversal after A remains all-zero
or has just its last bit set. Neither is t or its complement for
k ≥ 3, and A retains at least k−1 positions.

A transversal has one bit per position. Its adjacent XOR signature
has k−1 entries, omitting wraparound. Two signatures coincide exactly
when the transversals are equal or complementary. Take a binary
de Bruijn cycle of order k−1 starting with the zero window. Its last
window is 100...0. Existence follows by an Euler tour of the binary
overlap graph on words of length k−2: both degrees are two and
appending a desired string reaches it. Integrate the cycle bits by
successive XOR starting with zero, to obtain k-bit windows whose
signatures run through the cycle. A shift uses R or F according to
the desired incoming bit.

Start with A, run through the 2^(k−1) transversals in one fewer
permutation steps and finish with D. The final transversal is t or
its complement. At each internal cut the suffix has two fibres, the
current transversal and its complement, by bijectivity of the remaining
permutations. Earlier transversals are neither, so no internal interval
can be deleted. Deleting from the beginning leaves a suffix of rank
two or the identity. Deleting through the end leaves a prefix of
rank k or the identity.

Each internal suffix covector is a multiple, modulo constants, of a
sign vector opposite on each position's two states. These vectors
lie in a common k-dimensional space. Hence all cut spaces lie in
a common k(2k−1)-dimensional tensor space. Trace removes a further
dimension since a nonzero covector there pairs nontrivially with
some vector in V. At k=8 there are 128 internal cuts in at most 119
dimensions even though length 129 is below 225. Thus interval deletion
and realizability alone cannot prove (2). These words are not shortest.

## Checks and limits

Run 'python notes/check-shortest-cuts.py --sample' with Python 3.
The default omits the random sample. For n=2,3,4 the program enumerates
unordered pairs of distinct transformations on labelled states and all
shortest reset words by subset BFS with ties. It finds 5, 270 and
25,728 synchronizing inputs with 6, 354 and 36,900 words respectively.
Repeated letters add only threshold-one synchronizing cases. For
n=5 through 9 it samples 3,000 inputs per degree with fixed seed,
one permutation and one perturbed permutation, using up to two
shortest words per input (15,244 words). Both tests succeeded on
every tested word. Full rank of integer representatives modulo
1,000,003 proves rational independence. Failure of a random draw
alone would not disprove (2).

The program checks the classical family through n=13 and the obstruction
for k=3 through 8, including exact reset BFS and every interval deletion.
Run 'lean +leanprover/lean4:v4.33.1 notes/ResetCuts.lean' for the
signature separation implication and arithmetic only. Structural
arguments are paper proofs. No priority claim is made.

For context see [Volkov's survey](https://arxiv.org/abs/2508.15655)
and [Rodaro and Venturi](https://arxiv.org/abs/2612.02285) on smallest
counterexamples. The [delay construction](delay-obstruction.md) satisfies (1) and violates (2).
No improved general upper bound is claimed.
