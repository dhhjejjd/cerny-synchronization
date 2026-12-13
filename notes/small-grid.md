# Escaping a small invariant space in the two-reflection problem

Let a synchronizing complete automaton on Z/n have two reflection
letters with offsets differing by a unit. Assume n is odd and has
at most three distinct prime factors. For a word w let h_w be its
indegrees minus one, and let H_i be the complex span of the h_w
through length i. Words act in reading order.

Choose a nonempty set J of divisors greater than one of n, closed
under multiples among the divisors of n. Each divisibility-minimal
member must involve at most two primes. Write E_J for the Fourier
space of orders in J, K for its dimension and D=n-K.

**Theorem.** Let e be a nonnegative integer. Assume

1. each order in J is detected by the imbalance of some word of
   length at most e+1;
2. E_J is contained in H_(K+e).

Every nonempty proper target expands by inverse image within n+e
letters. In particular e=0 gives the Cerny bound by starting with
a one-letter inverse collision and then growing at most n-2 times.

J is a selection. Other letter frequencies are unrestricted.
The [earlier grid theorem](grid-closure.md) took J to be all active
orders. The distinction matters because H_1 need not be orthogonal
to the grid space used below.

**Two-prime consequence.** For n=p^a q^b with p,q distinct odd
primes, choose J={n}. The two assumptions reduce at e=0 to activity
of n and inclusion of the primitive space in H_phi(n). More
generally a nonzero rational vector of pure order n in H_s suffices
for e=s-1. Indeed at least one word through s detects n. Append
phi(n) consecutive placements of a common sign costing at most
phi(n)-1 to the linear combination. For each placement g we have
g_* h_w=h_(wg), since g is a permutation. These copies span the
primitive space by rationality and Vandermonde evaluation. This
removes the row conservation hypothesis of the
[isolated top theorem](isolated-top.md) without increasing its cost.

The inclusion can be tested by subspace iteration from H_0=0 using
H_(i+1)=H_1+sum_f f_*H_i over letters f, since h_(wf)=f_*h_w+h_f.

## Why the dimension is small

Put W=E_J perpendicular, including the constants. Pick a minimal
order in J. If it is p^i, at least 1-1/p of the frequencies have
order divisible by it. Indeed the excluded frequencies have order
dividing n/p^(a-i+1), where p^a is the full p-part. For p^i q^j
the corresponding proportions multiply by the Chinese remainder
theorem. Thus K/n >= (1-1/3)(1-1/5)=8/15 and 2D<n.

## Two uses of dimension growth

Normalize the offset difference to one. Through length L-1 there
are L consecutive offsets of a common sign by alternating the two
reflections. Suppose a proper nonempty target S has no expansion
through n+e. Its indicator belongs to W. Otherwise a detecting word
from condition 1 followed by n placements gives a nonzero list of
gains with zero mean. Indeed the indicator and the imbalance have
rational entries, so their shared order occurs on the full primitive
orbit, which survives either orientation in Fourier correlation.

More generally, any positive weighted list of words of length at most
D whose pullbacks of S average to the constant |S|/n has every
pullback in W. All have weight |S| by nonexpansion. If one lies
outside W, condition 2 supplies an actual word through K+e with
nonzero gain on it. Prepend that word to the entire list. The new
gains average to zero with one nonzero, contradicting nonexpansion
since K+e+D=n+e.

We use the graph and label construction of the
[grid proof](grid-closure.md), recording its inputs to separate
the combinatorial step from the new dimension estimate. The
forbidden orders here are J. A minimal forbidden prime power
excludes one range of exponents, and a minimal forbidden two-prime
order excludes a rectangle of exponent pairs. Consequently W is an
intersection of spaces V_M or V_M+V_L, where V_t consists of
columns depending only on residues modulo t. The graph proof gives
a space U in W containing the indicator, of dimension d, with:

* d placements of cost at most d-1 giving a positive constant
  average on S, whose pullbacks belong to U;
* if all these pullbacks after a further common prefix u are in W,
  then u*U is contained in W.

For clarity, take vertices the prime powers dividing occurring
orders, joining two when they divide a common occurring order.
U is the sum of V_t for divisors t whose prime-power divisors form
a clique of present vertices. No such t can contain a minimal
forbidden order. With at most three chains one can delete a top
with clique neighbours repeatedly: compare two tops by how high
they see on the third chain and take the one seeing less, using
downward closure of adjacency. Restoring a power of p with
neighbour lcm l adds the orders dividing pl but not l. Multiply
the old averaging polynomial by 1+X^l+...+X^((p-1)l). The old
coefficient interval has length at least l, so this gives dense
positive coefficients through degree d-1 starting from 1. The
placed columns span the occurring characters by Vandermonde.
In each grid test a pulled-back odd-order character obeys equality
of opposite pair sums on every rectangle. A noncentral chord
midpoint fixes the unordered endpoints, so all relabellings obey
the test. On each block a residue label therefore uses at most one
axis, since its binary indicators are additive. Jointly occurring
pairs force the same axis for all nonconstant labels of a clique.
This gives the second property, as in the linked proof.

Apply the list test to each prefix u through D-d+1. The cumulative
spans of u*U start at dimension d and stay inside W for D-d+1
rounds. Equality at successive rounds yields an invariant space
E containing U inside W.

**Restart with the actual centred placements.** These columns lie
in E since U contains constants. Let their initial span have
dimension k>=1. Under further pullbacks they stay in E. As long
as the cumulative span has zero column sums, its dimension is at
most D-1 since E contains constants. Each round must strictly
increase dimension until escape: stabilization would give an
invariant zero-sum space containing a centred placed indicator,
whereas a reset pulls that column to a nonzero constant.
Hence a nonzero sum occurs through D-k additional steps. The
positive average still gives a gain of the desired sign. Total cost
is at most

    (d-1)+(D-k) <= 2D-2 < n.

This contradicts the assumption. In particular there is no need
to deduce that all letters preserve sums on E. The two growth
arguments are implications under the same nonexpansion assumption;
their word lengths are not concatenated.

## Both row tests and two-step isolation can fail

Let n=P Q with P=p^2 and Q=q^2 for distinct odd primes p,q.
On CRT coordinates define

    x = 1_(0 mod P) - 1_(p mod P),
    y = 1_(0 mod Q) - 1_(q mod Q),
    h = x+y+xy                         (pointwise product).

The values of h are at least -1 and sum to zero. Its orders are
precisely P,Q,n: the differences have primitive support in their
own coordinates, and the product has the product support.
Thus both row conservations fail and activity has gaps at Pq and
pQ. Take c congruent to p modulo P and q modulo Q. Use reflections
A,B of offsets c+3,c+4, the swap of states 1 and 2, and a letter f
of indegrees 1+h. The swap fixes h. Its rotation conjugates generate
all permutations, so every pair can be merged via a collision of f.

Choose f so that f_*h has nonzero fold modulo pq. Start with sorted
outputs. If this fold vanishes, exchange the output of input 0
with that of an input sent to 1. Such an input exists, and has a
different h-value since only 0 has value 3. The change in the
fold is nonzero.

H_2 is spanned by h, A_*h, B_*h and f_*h. A pure order-n combination
must give coefficient zero to f_*h by folding modulo pq. On the
lower orders the other three are x+y and its negative translates
by 3 and 4, because reflection at c negates x and y. No nontrivial
combination vanishes there: a polynomial of degree at most four
would vanish at all primitive P-th roots, of which there are at
least six. Thus even two-step isolation fails.

Nevertheless H_K contains E_{n}, where K=(P-p)(Q-q). Reflection
at c is A followed by three copies of BA, of length seven. It
fixes xy and negates x+y, so H_8 contains x+y. Its L consecutive
placements span the two lower orders, L=P-p+Q-q, and cost at most
L+7 including the prefix. Since L+7<=K, all lower components are
available in H_K. Take K consecutive placements of h at total cost
at most K and subtract their lower components inside H_K. The
remaining projections span the full primitive space. This verifies
both hypotheses with e=0.

## Checks and scope

Run [the checker](check-small-grid.py) under Python 3.10+.
It counts 488 nonempty antichains of minimal obstructions on
3^2 5^2 7^2 involving at most two primes per obstruction and checks
the dimension inequality. Seven CRT examples from 225 to 20449
states are checked by exact Fourier energies, folds and modular
rank witnesses. No shortest reset lengths are inferred from these
tests. No proof-assistant verification or priority claim is made.
For averaging background see [Steinberg](https://arxiv.org/abs/0910.0410).
The spectral inclusion is sufficient and has not been shown for
general two-reflection inputs. The unrestricted conjecture remains
open here.
