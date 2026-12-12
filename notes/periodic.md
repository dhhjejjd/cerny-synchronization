# Periodic indegree imbalances beyond semiprime degree

Keep the reflection hypotheses of [the preceding note](semiprime-reflections.md):
on Z/n two letters act by x ↦ a−x and x ↦ b−x with a−b a unit.
The complete automaton is synchronizing. Select any collection of letters
whose indegrees minus one are periodic modulo a common divisor m of n.
Other letters are unrestricted. Call an order d > 1 active if some selected
imbalance has a nonzero Fourier coefficient of order d. Put

    D = product of p over active prime powers p^j, counting each order once.

All active orders divide m, so D divides m. Assume D ≥ 2.

**Bound.** The reset threshold is at most

    1 + (n−2)m + (n/D−1)(2n−2−m).

In particular the Černý bound holds whenever m is proper and D ≥ 3,
or when m = D = 2. One active odd prime power of proper period
suffices if the selected imbalance has that period. For example, in
degree p^k for odd prime p, any nonzero imbalance of period dividing
p^(k−1) suffices. This leaves the full-period case outside this corollary.

**Divisibility.** Suppose a target S has no Fourier support in common
with the selected imbalances. For each active prime power p^j the
integer polynomial sum over x in S of X^x vanishes at a primitive
p^j-th root. The distinct monic cyclotomic polynomials therefore divide
it jointly in Z[X]. Evaluating at 1 gives D dividing |S|, since
Φ_(p^j)(1) = p. In particular different powers of the same prime
contribute separate factors. Rationality makes support constant on
each primitive order.

**Expansion.** If D does not divide |S|, choose a selected imbalance
sharing a frequency with S. Fold the indicator into counts modulo m.
The shared coefficient survives because its order divides m. By the
short placements in the preceding note, words of length at most m−1
realize all translations modulo m, possibly with a common reflection.
Their correlations with the imbalance have mean zero and are not
identically zero by the Fourier correlation identity. Reflection
conjugates the support and does not change it. A positive correlation
is precisely the gain in inverse image size under the chosen letter
followed by the placement. Thus expansion costs at most m.

For other proper nonempty targets the averaging argument in the
preceding note costs at most 2n−2, using all letters. Start with an
output of indegree at least two and take its inverse image in one step.
There are at most n−2 later expansions and at most n/D−1 starting
sizes divisible by D, since sizes strictly increase. Prepending each
expanding word yields the stated bound.

For D ≥ 3 and m proper, replace m by n/2 and n/D−1 by n/3−1
in the budget (both substitutions increase it weakly). The slack
below (n−1)^2 is then 7n/6−2, positive since n ≥ 6.
For m = D = 2 the original budget equals the square.

**Example.** In degree 18 take reflections −x and 1−x, and a letter
sending 3 to 0 and 12 to 9 while fixing everything else. Its imbalance
has period 9 and only order 9 active, giving D = 3. Add the transposition
(0 1) to ensure synchronizability: conjugation by rotations gives all
adjacent swaps, so any pair can be moved to a colliding pair.
The budget is 270 versus 289. This illustrates the criterion without
claiming an improved estimate for that particular permutation group.

The averaging method is due to Arnold and Steinberg
[2006](https://doi.org/10.1016/j.tcs.2006.02.003). The contribution here
is the divisibility budget for selected periodic imbalances. No priority
claim is made. The argument is on paper, with no new Lean formalization.
Run `python notes/check-periodic.py` for finite regression checks.
