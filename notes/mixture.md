# Changing return measures under an averaged law

The [common output condition](orbitlaw.md) required each return to
send the uniform laws of all cycles to the same distribution. We
give a bound without this requirement. It counts the masses of
subsets of return images and the rational rotation components.
The number of masses can still be large.

## Setup and bound

Let a prefix P send Q into C. A word w of length e>0 acts on C
by a permutation pi with cycle lengths l_1,...,l_s. A nonempty
finite list of nonempty return words, each of length at most L,
induces maps f from C to C. Suppose pi and these maps synchronize
C. Write T for pushforward by pi and A for uniform averaging
separately within each cycle. Choose positive coefficients q_j
summing to one such that

    A = sum_{j=0}^D q_j T^j.

One can use the order of pi minus one for D, or convolve uniform
averages over the distinct cycle lengths. Choose a strictly
positive rational probability column v on C and strictly positive
return probabilities lambda_f satisfying

    mu_f = f_* v,        v = sum_f lambda_f A mu_f.             (1)

Condition (1) is automatic for strongly connected induced systems.
Choose any positive rational return probabilities. After averaging,
the total mass on each cycle evolves by a rational Markov chain
on cycles. Its edges are exactly the possible transitions between
cycles under returns. Strong connectivity makes this chain
irreducible. Its positive stationary law is rational by the
normalized linear equations. Distribute its mass uniformly on
each cycle. The strong connectivity assertion concerns the
induced system on C, not necessarily the original automaton.

Let M be the largest point mass of any mu_f. Define

    B = number of distinct values in [M,1) among all mu_f(S),
        over all returns f and subsets S of C,
    K = sum_i tau(l_i) - 1,

where tau counts positive divisors. Count a value only once even
when several different measures attain it.

**Theorem.** The reset threshold is at most

    |P| + L + B K (L+eD).                                    (2)

Only an averaged identity is needed. This combines the
[rotation argument](orbitlaw.md) with [stationary mass growth](weighted-levels.md).
For background see Berlinkov and Szykula on [induced automata
and stationary extension](https://arxiv.org/abs/1412.8363).
The gain below changes the reference measure as well as the
target. Counting the masses of v itself could be more expensive.

## Proof

All spans are rational. Set

    V_0 = span{ T^j mu_b - v : all returns b, 0 <= j <= D },
    V_(i+1) = V_i + sum_{b,j} T^j b_* V_i,   0 <= j <= D.

These spaces are rotation invariant. Indeed v is fixed by T, and
(T-I) times the averaging polynomial annihilates T in the sense
that (T-I) sum q_j T^j = 0. Thus the first D+1 powers span every
power, including the next one. The spaces lie in the zero-sum
space, which has K rational simple summands counted with
multiplicity. Each cycle contributes one summand per cyclotomic
factor of z^l-1 and the total-sum constraint removes one trivial
summand. Explicitly, project by rational polynomials onto the
components for the distinct cyclotomic factors and take dimensions
over their respective cyclotomic fields. Every strict increase
raises the sum of these dimensions.

Unless M=1, V_0 is nonzero. Otherwise every return and rotation
preserves v, contradicting synchronization on a set of size at
least two. Hence if M<1 we have K>=1 and V_(K-1) is already
stable. If M=1 one return alone collapses C, proving (2).

For each i, V_i is exactly the span of d-v for the following
actual distributions d. Start from some mu_b, rotate by a
permitted exponent, then apply at most i pairs consisting of a
return and another rotation. This follows by induction from

    T^j f_* d - v = T^j f_* (d-v) + (T^j mu_f - v).

The second term is already in V_0, so subtraction gives the
reverse inclusion too. Crucially, for each fixed number of
pairs the mean of d equals v when all returns, including the
starting choice b, and all rotations are independently drawn
with the probabilities in (1) and q. All choices have positive
probability.

Take a target S with 0<mu_f(S)<1. The functional sending x to
the mass of S under f_* x cannot annihilate the stable space.
If it did, starting at any mu_b and applying any word of the
induced system followed by f would give S mass mu_f(S). Indeed
arbitrary rotations are included by invariance, and each return
updates deviations by the displayed identity. A reset followed
by f gives mass zero or one, a contradiction.

There is therefore a distribution d as above with at most K-1
pairs for which f_* d gives a different mass. Average over
choices with this same number of pairs. The mean is mu_f(S),
so some choice strictly increases it. In forward order this is
a word u of at most K rotations each followed by a return, ending
in f. It gives

    mu_b(u^(-1) S) > mu_f(S).

Begin with a maximizing singleton and measure. At each inverse
growth replace both by the new target and measure. At most B
steps reach mass one. Since v has full support, the current
target then contains the entire image of the current return.
Prepend that return and P. This proves (2).

## Two square criteria

Suppose a letter a has s>=2 cycles of common prime length p,
with maximum transient height H. Set C equal to the periodic
states, P=a^H, w=a and use returns b a^H for chosen letters b.
Assume synchronization on C and (1). Here K=2s-1, D=p-1.

1. If the entries of every mu_f are multiples of 1/p, then
   B<=p-1. Thus the bound is at most

       2H+1+(p-1)(2s-1)(p+H) <= (sp+H-1)^2.

   The difference is H^2+(p+2s-5)H+(s-1)^2 p^2-p. For uniform
   v, divisibility of all return fibre sizes by s suffices for
   this grid. The fibres may be distributed unevenly among input
   cycles. More generally it suffices to have B<=p-1 directly.

2. If H=0, v is uniform and every return fibre has even size,
   then B<=sp/2-1 and the bound is at most

       1+(sp/2-1)(2s-1)p <= (sp-1)^2.

   The difference is p(sp/2-1). In both criteria using uniform
   v requires the average incoming totals on each cycle to equal
   p, with positive probabilities for the selected returns.

## A family outside the common output condition

For odd prime p take two p-cycles X,Y with a adding one.
Define f by sending both X_0,X_1 to X_0, both Y_0,Y_1 to Y_0,
and both points at index i>=2 to Y_i. Let c exchange the output
rows of f. Each map has p fibres of size two, with row totals
2 and 2p-2 in opposite orders. Equal probabilities give (1)
with uniform v.
For each map the two input cycles have different output laws,
as seen at the images of index zero.

On indices, f collapses 1 to 0 and fixes the rest. Together with
rotation this merges the indices. For example, starting with
the singleton 0, the inverse collapse gives {0,1}. Rotating
this interval forward by one via inverse powers and pulling
back by the collapse extends it by one repeatedly. Once all
indices coincide, rotate to index 2 and apply f to merge the
rows. Thus the first criterion applies. This example separates
hypotheses without making a claim about sharpness.

## Checks and limits

Run [check-mixture.py](check-mixture.py) with Python 3.10+.
The script tests all nontrivial subsets of every return support
in 299 synchronizing instances out of 300 random equal-fibre
samples, another 44 synchronizing samples with unequal stationary
row weights, and eight lifts of the displayed family. It builds
the words from the changing measures and replays them on the
original states. These finite tests are not formal verification.
The argument does not bound B adequately for every input. Even
when (1) is automatic the unrestricted square remains open.
