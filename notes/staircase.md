# Two prime divisors and a letter of rank n−2

**Theorem.** Let n = p^a q^b with distinct odd primes p,q and
a,b ≥ 1. A synchronizing complete deterministic automaton on Z/n
containing two reflection letters with offsets differing by a unit
and a letter f of rank n−2 has reset threshold at most (n−1)².
In fact every proper nonempty target expands by inverse image in
at most n steps. Other letters are arbitrary.

The point is to pass from the frequencies of a single binary target
to a larger invariant space before counting rows. The final grid
may be different from the two original matching periods.

## 1. Reduction

Write P = p^a, Q = q^b. Words act from left to right; a pullback
w*F is the function x ↦ F(w(x)). Use complex column spaces and let
V_t consist of functions factoring modulo t for t dividing n.

For a triple output use the [single-period proof](reflection-span.md).
Otherwise f has double outputs x,y and missing outputs z,w. Set

    m = gcd(n,x−z,y−w),    l = gcd(n,x−w,y−z).

By the [two-test theorem](two-tests.md) and its reductions we need
only treat incomparable periods with lcm(m,l) = n. Relabel if needed:

    m = P q^j,    l = p^i Q,    j < b,    i < a.

Let h be the indegree of f minus one. The orthogonal complement W of
its shifts is V_m + V_l, of dimension D = m+l−gcd(m,l) < n.
Indeed two pairs of odd-order roots of unity with the same sum
coincide as multisets: a nonzero midpoint determines a unique chord
(including a repeated endpoint), and antipodal pairs are impossible.
Applying this at every Fourier order gives exactly the two matchings.

We use the same chord fact in the following form.

**Label lemma.** Suppose the pullback by a word u of a character of
order t belongs to V_M + V_L. Then u*V_t is contained there.
In the grid of residues modulo M and L, compatible pairs form a
rectangle in each block modulo gcd(M,L). Membership means constancy
on each cell and zero alternating sum on every rectangle, since
one can subtract a fixed row and column in each block. The character
distinguishes the t labels. Equality on cells therefore survives
any relabelling. On a rectangle the two opposite pairs of character
values have equal sum, hence identical multisets by oddness. Every
function of the labels satisfies the same equality. This proves
the lemma even for composite t.

## 2. A balanced list of exactly the required length

Suppose a nonempty proper target S, identified with its indicator,
does not expand within n steps. Scale the coordinates so the two
reflection offsets differ by one. For any length parameter L one
has L consecutive offsets of a common sign at cost ≤ L−1, using
centred rotations for odd L and alternating reflections for even L.
The [two-test length argument](two-tests.md) gives S in W. It also
gives the following rule. If a positive weighted list of words costs
at most D per word and its pullbacks of S average to the constant
|S|/n, every pullback lies in W. Indeed all have weight |S|. If
one is outside W, among n−D consecutive placements v some placed
copy pairs nontrivially with h, since n−D consecutive shifts span
the cyclic orbit space and reversal preserves W. Prepending f v
to the whole list gives a nonzero gain and mean zero, at cost ≤ n.

Take the maximal orders in the Fourier support of S under divisibility.
Write them t_1,...,t_k in increasing p-exponent, hence decreasing
q-exponent. Put

    U = sum_i V_(t_i),    d = dim U,    c_i = gcd(t_(i−1),t_i) for i ≥ 2.

All these spaces lie in W since every t_i divides m or l. The new
frequency set at stage i overlaps the preceding union exactly in the
orders dividing c_i: among earlier gcds the immediate predecessor
gives the largest one under divisibility. Thus

    d = t_1 + sum_(i≥2) (t_i−c_i).

Use the polynomial

    (1 + X + ... + X^(t_1−1))
    times the product over i ≥ 2 of (1 + X^c_i + ... + X^(t_i−c_i)).

It has degree d−1. Every coefficient through this degree is positive:
before adding each factor the current coefficient interval has length
at least t_(i−1) ≥ c_i. It vanishes on every nonconstant frequency
of U. At stage i, a t_i-th root not already covered is not a c_i-th
root, so the new geometric sum vanishes there.

Weight d consecutive placements by these coefficients and normalize.
Their pullbacks of S average to the required constant for either sign.
They also span the translates of the chosen orientation of S by cyclic
dimension, as that dimension is at most d. In particular their complex
span contains a character of each maximal order by Fourier projection.

## 3. Obtaining an invariant space

Prefix the list by any word u of length at most D−d+1. Balance
persists and the cost is at most D. Hence the pullbacks by u of
the chosen characters lie in W. The label lemma now gives

    u*U ⊆ W    for every |u| ≤ D−d+1.

This is why the starting dimension is d even if the original target
is missing some frequencies of U. Form E_j by spanning u*U for
|u| ≤ j. Equality at two consecutive stages implies invariance under
every letter. Since E_0 has dimension d and E_(D−d+1) has dimension
at most D, equality must occur. Call the resulting invariant space E.
It contains S and is spanned by characters since the reflections
generate a cyclic shift with simple spectrum.

The lcm of the orders in E must be n. Otherwise let it be e < n.
All functions in E factor modulo e and they separate residues modulo
e, by the character description. Invariance makes reduction modulo e
a congruence. Its synchronizing quotient expands the induced proper
target within 2e−2 ≤ n by the [averaging argument](reflection-span.md),
and equal block sizes lift the gain. This contradicts our assumption.

## 4. A row count that occurs exactly once

Some order in E contains the full p-part P. Choose the largest such
order r = P q^s. Since E lies in W, s ≤ j. Every other order either
divides r or divides n/p. Hence

    E ⊆ V_r + V_(n/p).

The character of order r pulls back under f into this grid space.
A character with order divisible by Q also exists by the lcm property.
By the label lemma applied to both,

    f*V_r ⊆ V_r + V_(n/p),    f*V_Q ⊆ V_r + V_(n/p).

The new grid has p rows and B = q^(b−s) columns per block, with
one state per cell. Rows are residues modulo r. Both p and B are
at least three and coprime. Each row receives total indegree B
because r divides m.

On any input block the output label modulo r depends only on rows
or only on columns. Indeed each binary label indicator is additive
and uses at most one axis: a change in one summand forces the two
binary endpoints, fixing the other summand. Two nonconstant disjoint
indicators cannot use opposite axes since their supports would meet.
For each output label, counting inputs therefore gives B = uB + vp
with nonnegative integers u,v. Coprimality forces u = 1 and v = 0.
Thus f permutes entire rows.

Now let C indicate the residue x modulo Q. Each row has zero or one
point of C by the Chinese remainder theorem, since lcm(r,Q) = n.
Among the exceptional points exactly x and w belong to C. Indeed
x ≡ w and y ≡ z modulo Q, and equality between the two pairs would
force Q to divide m. The affected rows are distinct: x,z agree
modulo r, as do y,w, and coincidence would force P to divide l.

Pulling C back by f therefore changes one row count from one to two
and another from one to zero, up to the row permutation. Exactly
one row has count two. But f*C lies in the new grid space. Any binary
column there with a row count strictly between zero and B uses the
column axis on that block. All p rows then have the same count.
Consequently the multiplicity of two is divisible by p, a contradiction.

This proves the expansion assertion. Growing a singleton collision
output in one step, then expanding at most n−2 more times, gives
1+n(n−2) = (n−1)².

## Scope and finite checks

Run 'python notes/check-staircase.py'. It tests 318 lists of maximal
orders with exact integer weights, 89,725 unordered pairs with repetition
of odd-order roots by cyclotomic reduction, and 75 choices of matching
and refined grid parameters. These are component tests.

For a concrete example take n = 675, m = 135 and l = 225 with reflections
−x, 1−x. The letter f sends 135 to 0, 225 to 360, swaps 1 and 2 and
fixes everything else. It preserves neither original coordinate. Add
the swap (0 1) as a separate letter if desired to guarantee synchronization
by generation of all permutations. For the union of residue 0 modulo
135 and residue 1 modulo 225 the script checks that f, then −x−90,
then f, then x−134 expands the target from 8 to 9 in 451 letters.
No shortest-length claim is made.

Run 'lean +leanprover/lean4:v4.33.1 notes/Staircase.lean' for the
dimension and length inequalities, the axis count and the final
divisibility obstruction. The structural proof is on paper.
The averaging method follows [Arnold and Steinberg](https://doi.org/10.1016/j.tcs.2006.02.003).
See also [Volkov's survey](https://arxiv.org/abs/2508.15655).
No priority claim is made. The ordering of maximal divisors in Section 2
uses the two-prime hypothesis. This proof does not settle arbitrary
odd degree, even degree, or the unrestricted conjecture.
