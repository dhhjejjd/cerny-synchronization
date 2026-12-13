# The first exceptional sign pattern for primitive projection

Let d>1 be odd with smallest prime p. Let u be a nonzero real
zero-sum vector on Z/d with at most p positive entries.

**Boundary lemma.** If all primitive Fourier coefficients vanish,
the positive sites are exactly one coset of the subgroup of size p,
i.e. one complete residue class modulo d/p.

This sharpens the strict inequality in [the sparse criterion](sparse-grid.md).
For d>p the difference of indicators of two distinct such cosets
attains the exception. The conclusion concerns the positions of the
positive entries only. It does not assert their values are equal.

## Separation

Use the CRT blocks from the [primitive projection argument](sparse-grid.md).
A block fixes all but the last digit in each prime power. Within
each block, a test array with zero sums on every axis line belongs
to the primitive space, by the product of the mean-subtraction
projections. Different blocks can be handled independently.

Write S for the positive sites. The case |S|<p follows from the
earlier lemma. Suppose |S|=p and no p-line is full. Index occupied
p-lines by i, with marked digit sets A_i of sizes t_i. On each
line start with the zero-sum function

    a_i(x) = p 1_{A_i}(x) - t_i.

Extend it to any line j in its block by multiplying by B(j,i),
the product over other axes r of 1 for equal digits and -1/(r-1)
for different digits. Set B=0 across blocks. Each extension has
zero line sums on all axes. Put L=p+1. Off the diagonal,

    -1/L <= B(j,i) <= 1/L^2,

because every other prime is at least p+2 and positive products
need two changes. This also covers pure powers.

We will sum the extensions with weights in (0,1]. At any unmarked
point the self term is nonpositive. Each foreign term is at most
t_i/L since (p-t_i)/L^2 <= t_i/L. Thus p/L is an upper bound
outside S. A foreign term costs at most (p-1)/L in the lower bound
at a marked point, before weighting.

**All t_i <= p/2.** Use unit weights. A marked point on line i
receives at least

    (p-t_i)(1-(p-1)/L) >= 1,

since there are at most p-t_i other lines.

**One heavy line of size t>p/2, h=p-t >= 2.** Use weight one on
it and half on the others. On the heavy marks the lower bound is
h(1-(p-1)/(2L))>1. On a light mark of line i it is at least

    (p-t_i)/2 - (h-t_i)(p-1)/(2L) - t/L
    >= t/2 - t/L >= 1.

Indeed the heavy function has absolute value at most t, and
p>=5 and t>=3 here.

**One line of size p-1 and one singleton.** Keep the heavy weight
one and set the singleton weight to 5/(4(p-1)). The singleton
function after scaling takes values 5/4 and -5/(4(p-1)).
On heavy marks the sum is at least 1-5/(4L). At the singleton
the heavy term is at least -1/L, since its positive value before
extension is 1 and (p-1)/L^2 < 1/L. So the sum there is at least
5/4-1/L >= 1. Outside S the improved upper bound is

    (p-1 + 5/(4(p-1)))/L < 1-5/(4L),

using 5/(4L^2) <= 5/(4(p-1)L) for the singleton contribution.

In every case the sum strictly separates S from its complement.
Its pairing with u is positive by equality of the two masses,
contrary to orthogonality. This proves the lemma.

## Two reflections

Take a complete synchronizing automaton on Z/n with two reflection
letters whose offsets differ by a unit. Let n be odd with least
prime p. Choose a nonzero rational linear combination v of letter
indegrees minus one, with exactly p positive sites S.

**Position test.** For each divisor d>p of n divisible by p,
require that S modulo d does not fill a single complete p-line.
Then the detected orders of v are closed under multiples.
Indeed fold v by summing on residues modulo d. A nonzero fold
missing its primitive order would need at least the smallest
prime of d in positive positions, hence exactly p, and the lemma
would force the excluded pattern. At d=p a zero-sum fold without
primitive frequencies is automatically zero. Thus every missing
order has zero fold and all its divisors are missing as well.

The test can be shortened. It suffices to check the pure powers
p^i for i>=2 and the products pq for other primes q dividing n.
A full line at d projects to one at p^i if p^i exactly divides
d and i>=2, or at pq if i=1 and q divides d/p.

**Reset consequence.** Under the position test every nonempty
proper target expands by inverse image within n letters if

* n has at most two distinct prime factors, or
* n has three distinct prime factors and p=3.

Indeed for the second case a minimal detected order on three
axes would give a nonzero folded array with every line sum zero,
requiring at least four positive entries by slicing. In both
cases every minimal detected order uses at most two primes.
With K supported frequencies, K consecutive placements of common
sign of v span the supported space by rationality and Vandermonde,
and cost at most K-1 reflection letters after the original letter.
Each detected order is detected by some letter. These are the
hypotheses of the [small invariant grid theorem](small-grid.md)
at e=0. One inverse collision followed by at most n-2 expansions
gives the bound (n-1)^2.

For example when n=3qr with distinct primes q,r>3, three positive
sites occupying fewer than three residues modulo 3 always pass.
At n=315 take +1 on 0,1,2 and -1 on 3,4,5 with zero elsewhere.
It passes at 9,15,21. Order 3 is absent, so the argument also
applies with incomplete Fourier support. These are realizable
indegrees by adding one to the vector.

## Checks and scope

Run [the Python checker](check-boundary-line.py). It checks strict
separation in integer arithmetic on all p-site configurations
containing the origin except full lines for 3 x 5 x 7 and 5 x 7
(5355 and 46375 cases), plus selected larger grids and two folds.
Translation brings any nonempty configuration to the origin.
The checks are finite regression tests. There is no proof-assistant
formalization here. The projection lemma permits any number of
odd primes. The reset conclusion uses the stated grid restrictions.
Full lines may break upward closure. Neither the general reflection
case nor the unrestricted Cerny conjecture follows.
