# A sector obstruction to a uniform two-prime averaging budget

Use reflections x ↦ −x and x ↦ 1−x on Z/n, with n a product of
powers of 2 and 3. Let S be a proper nonempty target. Write k for
the dimension of the span of its centred translates. Let l be the
least length limit such that some probability distribution on words
in the two reflections of length at most l gives a constant average
of their pullbacks of the indicator of S.

The [paired-order estimate](paired-orders.md) pays a uniform extra
cost R for exceptional sizes. The usual dimension argument starting
from a balanced list of placements gives cost at most n plus the
placement length minus the initial centred rank. Even allowing all
nonnegative weights and using the full translate rank, the excess
l−k cannot in general be bounded by R.

**Theorem.** For every integer t ≥ 1 there is a complete synchronizing
example with orders 2 and 3 active and a target sharing no active
order, such that in the notation of the linked note

    A = B = M > 0,    R = 5M,    l−k > (11t/80) M.

In particular t=40 exceeds the reserve. The target itself expands
in exactly two steps. This separates the cost of the averaging
certificate from the shortest expansion. It leaves open compensation
across sizes and faster dimension growth after the placements.

## Choosing nearby orders

Let L be the smallest power of 3 greater than 6t. Choose t pairs
(x_i,y_i) of powers of 2 and 3 respectively with x_i ≥ 256 and
y_i ≥ 243L. Require d_i=x_i y_i pairwise incomparable and

    D = min d_i,    max d_i < 5D/4.

For existence take x = 2^(8+j) for 0 ≤ j < 8t. Choose the smallest
power y of 3 at least 243L with xy ≥ H = 2^(8t+7)·243L. All products
lie in [H,3H). Split this into eight half-open intervals of length
H/4 and take t products in one interval. Their distinct powers of 2
give distinct products. The ratio condition excludes divisibility.
Set n = lcm of the chosen products.

## An even binary mask

Number the pairs from i=0 to t−1. For each i include the residues z
satisfying all three conditions below, and also their negatives.
Remainders are taken in the usual nonnegative ranges.

    z mod L belongs to {3i+1,3i+2,3i+3},
    z mod x_i < x_i/2,
    z mod y_i < y_i/3.

The signed selector triples modulo L are disjoint. This gives an
even binary mask. Within a selected residue modulo L, exactly a third
of the lifts on the 3-coordinate pass the last test and half of the
2-coordinate passes its test. Thus the density is t/L. Each triple
is balanced modulo 3, and the half interval on the 2-coordinate is
balanced modulo 2. Neither order 2 nor order 3 occurs.

Each signed piece factors modulo d_i. On the 2-coordinate the two
values half a period apart sum to one, so only the constant and
primitive x_i frequencies can occur. On the 3-coordinate summing
over the three lifts modulo y_i/3 gives the selector modulo L.
Thus frequencies have order dividing L or equal to y_i. Negation
preserves these restrictions. By the Chinese remainder theorem,

    k ≤ sum_i (1+x_i/2)(L+2y_i/3) ≤ (17/48) sum_i d_i.

The last inequality follows from (1/256+1/2)(1/243+2/3) < 17/48.
Here Fourier support counts the rational translate dimension after
complexification.

Every d_i actually occurs. On its product grid take the difference
under a shift by x_i/2 on the first coordinate and by y_i/3 on the
second, composing the two difference operators. This kills all
orders properly dividing d_i. At first coordinate zero and second
coordinate 3i+1 the signed piece has mixed difference of magnitude
one, since the selector is unchanged and its negative is absent.
No other piece can contribute order d_i by incomparability.
Rationality gives all primitive frequencies of each such order.

## Why even arbitrary placement weights cost too much

Words through length l produce, on this even mask, translates with
integer offsets in an interval of diameter l. Indeed for l=2r rotations
give offsets from −r through r and reflected offsets after negation
are in that interval. For l=2r+1 the reflected offsets after negation
are −r−1 through r and include the rotational range.

Collect the weights by offset, moving the first occupied offset to
zero. The resulting polynomial has nonnegative coefficients, degree
at most l and nonzero constant term. Constant average forces it to
vanish at exp(±2πi/d_i) for all i by Fourier transformation.

By Obrechkoff's inequality a polynomial of degree h with nonnegative
coefficients and nonzero constant term has at most 2αh/π zeros in
the closed sector |arg z| ≤ α for 0 < α ≤ π/2. See Eremenko and
Fryntov, [Remarks on the Obrechkoff inequality](https://www.math.purdue.edu/~eremenko/dvi/fryntov6.pdf),
equation (1). Taking α=2π/D gives

    2t ≤ 4l/D,    l−k > (1/2 − (17/48)(5/4)) tD = 11tD/192.

## Realizing the spectrum and checking actual expansion

For each nonconstant order d dividing n absent from the mask, repeat
modulo d the coefficients of the following polynomial, reduced
modulo X^d−1:

    product over primes r dividing d of (1−X^(d/r)).

This zero-sum imbalance has entries in {−1,0,1} and detects exactly
order d. Indeed the subset sums of the steps are distinct modulo d
by coprimality, and evaluation at a d-th root is nonzero precisely
for primitive roots. Adding one gives legitimate indegrees. Use one
such letter per absent order, including all assignments of the inputs
for d=2. Both primes are active. The inactive nonconstant orders
are precisely the supported ones, so by divisibility of totients

    A = B = M = max_i φ(d_i) = max_i d_i/3 < 5D/12.

This proves the stated ratio. The order-two letters have indegree
two at even outputs and zero at odd outputs. Any chosen pair can
be merged by one such letter, ensuring synchronization. No single
letter expands S by disjoint spectra. One order-two letter can have
its preimage of S contained in the even states, since that preimage
has size |S| < n/2 and inputs can be reassigned. Another doubles
that size by inverse image.

Run [the checker](check-sector-obstruction.py) with Python 3.10+.
It checks integer bounds through selected instances including t=40
and 100. A separate smaller mask in degree 1944 checks the Fourier
support and imbalance identities by exact divisor inversion. The
large masks are not enumerated. The proof uses the cited sector
theorem and has no proof-assistant formalization. No priority claim
is made. Neither the two-reflection bound nor the Černý conjecture
is refuted.
