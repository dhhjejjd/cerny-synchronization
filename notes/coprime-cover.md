# Coprime periods and letters of rank n−2

Let a synchronizing complete automaton on Z/n contain the two reflections
x ↦ A−x and x ↦ B−x, with A−B a unit. Other letters are unrestricted.

**Odd-degree corollary.** Suppose a letter has rank n−2 and two
double outputs a,b and two missing outputs c,d. If n is odd and

    gcd(n,b−a,c−a,d−a) = 1,

every nonempty proper target expands by inverse image in at most n
steps. The reset threshold is at most (n−1)². The other rank n−2
pattern, a triple output, is already covered in every degree by the
[single-period criterion](reflection-span.md).

## A more general criterion

Take a nonzero rational linear combination h of the letter indegree
vectors minus one (each vector is centred before combining).
Let Z consist of orders r dividing n at which the polynomial of h
vanishes on primitive r-th roots. This includes 1. Rationality makes
vanishing independent of the primitive root chosen. Put

    D = sum of φ(r) over r in Z.

Suppose there are pairwise coprime divisors m_i of n such that each
r in Z divides some m_i and each m_i ≤ D. Then the same expansion
and reset bounds hold. For Z = {1} use the single divisor 1.
The cover need not be exact. For example Z = {1,3,4} has D = 5
and admits 3 and 4 even though 2 is absent.

**Finding a cover.** Group the orders greater than one by connected
components, joining two when they share a prime. Take the lcm within
each component. These lcms are pairwise coprime. Each component must
lie in a single member of any admissible cover, so the size test on
these lcms is necessary and sufficient for this criterion.

## Proof

Let W be the orthogonal complement of the cyclic shifts of h. Fourier
diagonalization gives dimension D and identifies W with the columns
supported on the orders in Z. Thus W is invariant under reflection.
Every real column there is a sum of real functions of the residues
modulo the m_i, by grouping its Fourier modes (assign the constant
once). The residues vary independently by the Chinese remainder theorem.

A binary column in W depends on at most one such coordinate. Indeed,
a nonzero change in one summand forces a difference of ±1. Holding
these two coordinate values fixed forces the two binary endpoints for
every choice of the other coordinates, so the remaining sum is constant.
Moreover two proper nonempty binary columns in W of equal weight must
use the same coordinate. Otherwise their densities would be a/m and
b/l with 0 < a < m and gcd(m,l) = 1. Then m divides a, impossible.

We use the placements of the [preceding proof](reflection-span.md).
After scaling A−B to 1, for each L there are L consecutive offsets
g_i(x) = εx+i of one sign at cost ≤ L−1. Use consecutive rotations
centred at zero for odd L, and alternating reflections starting from
either letter for even L. Any n−D consecutive shifts of h span its
orbit space by the cyclic dimension argument: an earlier dependence
would make the preceding span shift-invariant. Reflection preserves
this space. Thus for any column F outside W, among these L = n−D
placements some actual letter f satisfies

    sum_y h_f(y) F(g_i(y)) ≠ 0,     h_f(y) = |f⁻¹(y)|−1.

This follows by linearity even for signed combinations. For a target
outside W use L = n instead. Summing over all offsets gives zero,
so for that letter some placement expands at total cost ≤ n.

Let the target S now be in W, proper and nonempty, of least period
t dividing the coordinate m identified above. Starting with equality
modulo t, refine states by agreement modulo t after all words of
length at most j at round j. Until a class modulo m splits there are
at most m blocks. If refinement stabilizes first, the stable congruence
is equality modulo some r with t dividing r dividing m, since it is
invariant under all rotations. On the synchronizing quotient the
[averaging argument](reflection-span.md) expands the induced target
within 2r−2 steps. Equal block sizes lift this gain, and 2r−2 ≤ 2m−2
≤ n since m ≤ D < n and m divides n.

Otherwise a word u of length ≤ m−t+1 separates modulo t two states
equal modulo m. Take t placements v_j modulo t of cost ≤ t−1.
The binary columns F_j(y) = 1_S(v_j(u(y))) sum pointwise to t|S|/n.
Some F_j fails to factor modulo m by least period t. If any column
has weight greater than |S| we are done. Otherwise all weights equal
|S|, and the no-switch argument above puts the distinguished F_j
outside W. Choose f and g_i as above for this column. With these fixed,
the gains for f g_i u v_j are precisely the displayed correlations.
They sum to zero over j and one is nonzero. A positive gain costs at most

    1 + (n−D−1) + (m−t+1) + (t−1) = n−D+m ≤ n.

A singleton at a collision output expands in one step, followed by
at most n−2 expansions. This proves the square bound.

## Exact zero orders for two double outputs

For the imbalance X^a + X^b − X^c − X^d set

    M = gcd(n,a−c,b−d),    N = gcd(n,a−d,b−c).

An order r dividing n is in Z exactly when r divides M or N, or

    r is even and a−b ≡ c−d ≡ r/2 (mod r).

Indeed two unordered pairs on the unit circle with the same nonzero
sum coincide: their common nonzero midpoint determines the perpendicular
chord uniquely, including the degenerate case. For zero sum both pairs
are antipodal. This proves the test also for even n.

In odd degree only the two matchings remain. Here D = M+N−gcd(M,N)
and gcd(M,N) = gcd(n,b−a,c−a,d−a). The coprime case follows, as does
the comparable case by using the larger period alone. The odd-degree
condition in the corollary is sufficient, not necessary.

## Boundary and reproducibility

For n = 45 and (a,b,c,d) = (0,24,9,15), the periods 9 and 15 overlap.
Take the union of residue 0 modulo 9 and residue 1 modulo 15. These
disjoint classes give a binary column in W with weight 8 and least
period 45. This disproves the single-coordinate step without coprimality.
It is not a counterexample to the reset bound.

Run 'python notes/check-coprime.py' (standard library). With a fixed
at zero, all 176,715 choices for 4 ≤ n ≤ 36, b nonzero and {c,d}
unordered disjoint from {0,b}, were checked independently by exact
Ramanujan sums of squared Fourier magnitudes. For this one imbalance,
171,788 have a single complete divisor set, 1,364 more pass the cover
test and 3,563 fall outside both tests. These count configurations,
not isomorphism classes or unsolved automata.

For the following examples take reflections −x and 1−x, the swap
(0 1), and a letter fixing all points except c→0 and d→b.
Independent inverse subset BFS checked all 303,096 proper nonempty
targets in total, including the sharper bound for targets in W.

| n | (b,c,d) | Z | reset threshold | maximum expansion length |
|---|---|---|---:|---:|
| 12 | (2,3,5) | 1,3,4 | 19 | 10 |
| 12 | (7,3,4) | 1,2,3,4 | 23 | 6 |
| 15 | (8,3,5) | 1,3,5 | 30 | 8 |
| 18 | (11,2,9) | 1,2,3,9 | 39 | 10 |

Run 'lean +leanprover/lean4:v4.33.1 notes/CoprimeCover.lean' for
the density obstruction and length inequalities. The spectral, binary
decomposition and automaton arguments are paper proofs. The averaging
method follows [Arnold and Steinberg](https://doi.org/10.1016/j.tcs.2006.02.003).
See [Volkov's survey](https://arxiv.org/abs/2508.15655) for background.
No priority claim is made. Arbitrary rank n−2, unrestricted double
reflections and the general conjecture remain open in this argument.
