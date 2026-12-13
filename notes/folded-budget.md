# Combining folded periods in the two-reflection budget

Let a complete synchronizing automaton on Z/n have two reflection
letters x ↦ A−x and x ↦ B−x with A−B a unit. Other letters are
unrestricted. For a letter f write h_f(y) = |f⁻¹(y)|−1. An order
e > 1 dividing n is active if some h_f has nonzero Fourier coefficient
at a primitive e-th root. Rationality gives the whole primitive orbit.

The [periodic budget](periodic.md) uses letters with a common period.
We allow the imbalances themselves to have full period and use different
folds at different sizes. The placement argument extends the
[prime-power gap argument](prime-power.md). The dimension estimate
uses the averaging method of [Arnold and Steinberg](https://doi.org/10.1016/j.tcs.2006.02.003).
No priority claim is made.

## A criterion with no restriction on the number of primes

Choose m dividing n such that every inactive order divides m. Put
q = n/m. Let D be the product of p over all active prime powers p^j
dividing m, with a factor for each distinct power. Then D divides m.

**Theorem.** Suppose m is proper and for some letter f the fold

    H(u) = sum of h_f(y) over y ≡ u mod m

has period r properly dividing m and is nonzero at a prime-power
Fourier order dividing m. Then the reset threshold is at most

    (n−1)² − (n−n/E−1)(m−r) + (m/D−1)(m−2) ≤ (n−1)²,

where E is the product defined as for D using just this fold.
In particular E ≥ 2. The condition on the outside orders uses all
letters jointly. No individual letter needs to detect them all.

## Saving steps at a prescribed size

Rescale so A−B = 1. For any divisor d of n and any letter f, fold
its imbalance modulo d. Suppose the fold has period r dividing d and
let E_f,d be the product for its nonzero prime-power orders. Folding
preserves evaluation at d-th roots.

For a target S of size k not divisible by E_f,d, its mask polynomial
and the fold share a nonzero primitive frequency. Indeed, if the mask
vanished at all the indicated prime powers, the product of the
corresponding distinct cyclotomic polynomials would divide it over
the integers. Evaluation at 1 would give E_f,d dividing k.

For either sign ε the gain for f followed by x ↦ εx+i is

    C(i) = sum_y h_f(y) 1_S(εy+i).

Summing C over each residue modulo d gives a nonzero mean-zero
correlation on Z/d, by the shared frequency. It is r-periodic by
the period of the fold. Thus it is positive on a whole class modulo
r. Among any n−d+r consecutive offsets there is a positive C:
the omitted d−r offsets miss r consecutive residues modulo d,
including a representative of the positive class. All lifts of that
representative are available, and their sum is positive.

For L odd, rotations of length at most L−1 give L consecutive offsets
by using both directions. For L even take the alternating reflections
of odd lengths through L−1 starting with either generator. These give
L consecutive offsets B−L/2+1 through B+L/2. With L = n−d+r the
total cost including f is at most n−d+r.

## Charging the exceptional sizes

If S shares any active order, the full correlation test costs at most
n by the same argument using all offsets. Otherwise its indicator has
period dividing m by Fourier inversion. It consists of q copies of
a mask modulo m. This smaller mask vanishes at all the active prime
powers dividing m, since evaluation of the full mask there multiplies
its value by q. Hence **qD divides k**. Counting the prime-power
factors after folding is important even when q and D share primes.

Such a target expands within n+m−2 steps. Centre its indicator by
subtracting k/n and take m placements of cost at most m−1. The columns
average to zero and span at least one dimension. Prepend all words
of length up to successive limits. While the span lies in the zero-sum
hyperplane it must grow at each step, since stabilization would make
it invariant and a reset would send a placed column to a nonzero
constant. Within n−1 steps some sum is nonzero. Averaging over the
placements for that same prefix then gives a positive sum.

More generally let s(k) be the maximum of 0 and all savings d−r
above with E_f,d not dividing k. Starting with one inverse collision
step, a valid budget is

    (n−1)² − sum_{k=2}^{n−1} s(k) + (m/D−1)(m−2).

Here m ≥ 2. Every E_f,d divides qD because the prime powers outside
m are all active and contribute exactly q to the full product.
Thus no saving is charged at an exceptional size. Starting sizes
increase strictly, and all individual cost bounds are positive, so
skipped sizes may be included. There are m/D−1 positive multiples
of qD below n when qD ≥ 2. For qD = 1 this count overestimates
the number from 2 onward, which is harmless. Prepending the expanding
words gives a reset.

For the theorem take just d = m and the stated letter. There are
n−n/E−1 eligible sizes. Since q ≥ 2 and D ≥ E ≥ 2, savings are
at least (m−1)m/2 while the surcharge is at most (m/2−1)(m−2).
This proves the claim.

## A full-period family

Let m ≥ 4 be even and n = 2m. Start with h(i) = (−1)^i on the first
m positions and zero elsewhere. Move the entry −1 at position 1 to
position m+1. Use any letter of indegrees 1+h, the two reflections
−x and 1−x, and the transposition (0 1). Rotations conjugate the
swap to adjacent swaps, so any pair can be moved to a collision.

The fold has period two. At each n-th root z with z^m = −1 the
imbalance polynomial equals 2/(1+z) + 2z, nonzero since a primitive
cube root cannot have a power equal to −1. Thus all outside orders
are active, including n. The sole nonzero imbalance has full period.
Here D = E = 2, giving a saving of m(m−2)/2 below the square.
For m = 6 the active orders are 2,4,12. The inactive orders 3,6
require a common cover of size at least 6, exceeding the dimension
1+φ(3)+φ(6) = 5 in the [coprime cover test](coprime-cover.md).
This compares sufficient conditions only.

## Checks and scope

Run [the Python checker](check-folded-budget.py) using Python 3.10+.
It assigns outputs in increasing order with the specified multiplicities,
checks rational cyclic ranks, and uses exact inverse subset BFS.

| n | reset threshold | budget | targets checked |
|---|---|---|---|
| 8 | 7 | 45 | 254 |
| 12 | 9 | 109 | 4094 |
| 16 | 11 | 201 | 65534 |

The proof is on paper. These finite checks provide no proof-assistant
formalization. When the inactive orders have lcm n, there may be too
few savings to pay for the exceptional sizes. The unrestricted
two-reflection problem and the general Černý conjecture remain open here.
