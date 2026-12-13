# The remaining spectrum in odd degree p²q

Let n = p²q for distinct odd primes p,q. Assume a complete synchronizing
automaton on Z/n with two reflection letters whose offsets differ by a
unit. An order greater than one dividing n is active if some letter's
indegree minus one has a nonzero Fourier coefficient of that order.
A word detects an order by the same test on its transformation.

**Reduction.** The reset threshold is at most (n−1)² unless the active
orders are exactly {pq}. In that remaining case put

    m = pq,    F = (p−1)(q−1),
    C = floor( ((F−1)(n−m) − (p²−1)(p−1)) / (n−F−1) ).

**Short word criterion.** The same threshold bound holds if any word
of length at most C+1 detects order n. In particular C ≥ 2. Thus any
counterexample here would need the single active order pq and every
word through length C+1 would have to miss order n.

The [transfer argument](transfer-p2q.md) now resolves the residual case
without requiring this first-detection deadline.

## Reduction

The [two prime-order results](second-prime.md) handle activity of p
or q. Assume both are inactive. Write V_d for functions factoring
modulo d and W for the constant and inactive Fourier spaces together.

Suppose first that n is active. If p² and pq are inactive then
W = V_(p²) + V_(pq). The [character lifting proof](second-prime.md)
applies with R=p², g=p, t=pq and W'=W. Here is why it does not need
activity of q. For a missed target the staircase list spans the
maximal characters and has length parameter l equal to the dimension
of their full residue spaces taken together. If expansion fails
through n, every pullback of these characters through length
dim W−l+1 lies in W: otherwise n−dim W consecutive shifts of the
letter imbalances detect a departure, and positive averaging gives
expansion. The odd-order rectangle argument lifts those characters
to all their residue labels. Dimension growth gives an invariant
space in W. A proper common period gives a synchronizing quotient
with expansion cost at most twice its degree minus two. Full period
forces a character of order p², so every letter pulls each p²-label
indicator into W. Each such output has q inputs by inactivity of
p,p². The binary rectangle count q=xq+yp forces a single whole row,
making all letters permutations on the p² rows, impossible.

In the other cases W is V_(pq), V_(p²)+V_q or V_p+V_q. These pass
the [coprime cover test](coprime-cover.md). A rational combination of
letter imbalances detecting the union of their supports exists by
avoiding finitely many proper linear subspaces. All cases give
expansion within n steps.

Suppose next that n is inactive and p² is active. At sizes not divisible
by p the mask has order p² by cyclotomic divisibility at one. Use the
[short positive test](paired-orders.md) at d=n with the letter detecting
p². The proof needs only a shared order, so the same n−φ(n) cost
applies: the polynomial [n/p](X)[p](X^(n/(pq))) kills all nontrivial
proper orders, with dense positive coefficients over n−φ(n) positions.
For the other sizes use ordinary averaging at cost at most 2n−2.
After a first inverse collision, the savings cover the excess since

    (n−n/p−1)φ(n) ≥ (n/p−1)(n−2).

Indeed (p−1)φ(n) ≥ n as (p−1)²(q−1) ≥ pq for distinct odd primes
(check p=3,q≥5 and p≥5,q≥3 separately). At least one order is active,
since permutations alone cannot synchronize. This leaves exactly {pq}.

## Sizes forced to be cheap

Assume now that only m=pq is active. Every letter imbalance is
m-periodic. A target sharing order m expands within m by the ordinary
correlation test on m consecutive offsets. A target missing m has
a mask folded modulo m whose p by q array is additive in its two
coordinates: Fourier inversion leaves only pure frequencies and
the constant. The entries are nonnegative integers. Subtracting
a minimum row contribution and transferring it to the column
contribution gives nonnegative integer summands (equivalently use
row and column differences from a minimum cell). Thus its size is
of the form

    qA + pB,    A,B nonnegative integers.

The same holds for the complement. In particular a size k is cheap
if either k or n−k is not representable. There are exactly F such
sizes in 1,...,n−1. Indeed in the residue class qa modulo p for
0 ≤ a < p the least representable integer is qa. The number of
positive gaps there is floor(qa/p). Summing gives F/2 because the
remainders permute all residues. Every gap is less than pq and
n>2pq, so reflection about n/2 adds a disjoint copy. In particular
size 1 is among the cheap sizes.

## Paying for a composite transformation

Let a word of length c+1 detect n. For targets with primitive
order n, follow this word by the n offset placements, each costing
at most n−1. For the sign provided by the placements the correlations
are not all zero and sum to zero. This gives cost at most n+c.

It remains to consider a mask missing both n and m. It is a sum
of functions modulo p² and modulo q. The coordinates are independent
and the function is binary, so a nonzero change in one summand
forces the other constant. A nonconstant target modulo q or modulo
p expands within n by prime averaging. A target of least period p²
has at least φ(p²) centred translate dimensions and costs at most
n+p²−1−φ(p²)=n+p−1 by the [averaging lemma](prime-power.md).
Such sizes are multiples of q, at most p²−1 of them.

Start with an inverse collision step. Charge all remaining sizes,
including any skipped. Save n−m on the F−1 cheap sizes. Allow c
extra on all n−F−1 other sizes and conservatively add another p−1
on every multiple of q. This proves the criterion by the definition
of C. To see C ≥ 2, divide the numerator by n. It is at least
2(F−1)/3 − (p−1)/q. For p=3 use F≥8 and q≥5. For p≥5 use
F≥2(p−1) and q≥3. Both lower bounds exceed 2.

## An infinite family with first detection at length three

Use reflections −x and 1−x, the transposition of 1 and 2, and f
sending residues p to 0 and q to p+q within every successive block
of length m, fixing all other points. Adjacent swaps are generated
by rotation conjugates, so the collision gives synchronization.
The imbalance of f repeats the coefficients of
(1−X^p)(1−X^q), detecting precisely order m. No word of length two
detects n. Indeed only f is singular, f²=f, reflections preserve
period m and the swap fixes the imbalance. But f followed by 1−x
and then the swap detects n. The reflection moves the imbalance
values at 0 and −1 to 1 and 2, giving 1 and 0. The swap therefore
adds a signed difference of consecutive point masses to an m-periodic
vector, nonzero at every primitive n-th root.

Run [the checker](check-residual-p2q.py) with Python 3.10+. It checks
42 ordered prime pairs for the counting inequalities and all words
through length two plus the displayed witness for 12 pairs. For
n=45 the cheap sizes are 1,2,4,7,38,41,43,44 and C=5. These are
finite checks, not proof-assistant verification. The averaging
method follows [Arnold and Steinberg](https://doi.org/10.1016/j.tcs.2006.02.003).
No priority claim is made. The example illustrates the criterion
without asserting that its threshold was previously unknown.
Bounding the first detection time in the residual case remains open
here, as do higher exponents in general.
