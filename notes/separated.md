# Separated four-cycle periods and the limit of uniform extension

Under the hypotheses of the [four-cycle target note](cycle-105.md),
suppose the target has interaction graph a four-cycle with coordinate
periods a,c,b,L in cyclic order. They are powers of distinct odd
primes. Orient so a < b. Write C=abc and H=ac−a−c.

**Claim.** If L > C+H, the target expands within n steps.

This is a paper argument for a separated range, without fixing the
three smaller periods. We also record why proving this kind of lemma
for every automaton cannot be the general strategy.

## Recovering missing placements

Use the shape and length arguments in Sections 1 and 3 of the linked
note. Each coordinate flattening of the binary indicator has rank at
most one after subtracting row zero, and each full edge product occurs
as a Fourier order. Put s=a+b−1, K=c(a+b)−a−b−c and M=sL+K.
The sum of the four edge spaces has dimension M+1. The polynomial

    P = [c](X^a) [b](X^c) [L](X^b) [a](X^L)

has degree M and kills all nonconstant edge frequencies. Here [j]
denotes the sum of the first j powers starting at exponent zero.

All gaps in its support are at h or M−h where 1 ≤ h ≤ H and h is
not a nonnegative combination of a,b,c. Indeed below bL a combination
can be normalized by reducing the coefficient of a modulo c and
then that of c modulo b, carrying the excess to b. Every integer
above H is a combination of a,c alone: choose the coefficient of a
in [0,c−1] giving the desired residue modulo c; the remainder is
a multiple of c greater than −c. The first three factors have degree
bL+K. Symmetry gives a dense middle interval since K < C < L, and
the copies at spacing L overlap on this interval. Also
K−2H=(b−a)(c−1)+c > 0.

If expansion fails, each cell or rectangle equation tested on the
placed target after an admissible prefix gives a sequence F as in
Section 3 of the linked note. It is a signed sum of at most four
translates, has mean zero, lies in the sum of edge spaces and vanishes
at all indices in the support of P. We prove it is zero. This recovers
the full equations, so the invariant-space argument there applies.

## A lower bound for the rank

Write F(t) periodically and G(t)=F(t)−F(t−C). In CRT rows modulo L
and columns modulo C, G has rank at most four: differencing cancels
the row-independent part of each translate. Since it also kills
the ac and bc edge spaces, every row is additive in residues modulo
a and b. At t=z+iL, 0 ≤ z < L, it vanishes for 1 ≤ i ≤ s−1.
Indeed both indices are strictly between H and M−H.

As a function of i this row lies in the s-dimensional sum of the
a- and b-periodic spaces. Values at s consecutive indices determine
it by the Vandermonde matrix. Thus it is a multiple of a fixed
sequence, normalized to one at i=s. The sequence is the coefficient
list of

    B(X)=(1−X)(1−X^(ab))/((1−X^a)(1−X^b))

read cyclically modulo ab with the constant coefficient at i=s.
Indeed this is a polynomial of degree ab−s and its Fourier support
is the union of the a- and b-frequencies, with no zeros on that
union by cancellation of simple factors. Let λ_z=G(z+sL).
If nonzero λ_z occur in every residue modulo b, projection of the
rows onto b-periodic columns has rank b. In CRT column coordinates
the index i is (column−z)/L modulo C, so the projected nonzero rows
give all b translates, with a common invertible change of scale.
Since b ≥ 5 this is impossible.

## Why every residue occurs

Assume F nonzero. The generating series of its nonnegative terms is

    I(X) + X^M Q(X)/P(X),

where I is supported on the initial gaps and the nonzero Laurent
polynomial Q is supported on signed gaps ±h. To see this, use the
palindromic recurrence of P and truncate the product of P and the
initial data below M. A unit initially at h contributes X^h and
a correction with Q supported on indices h−i for 0 ≤ i ≤ h with
nonzero coefficient of P at i. Each h−i is a positive gap by the
combination test. A unit at M−h gives the reflected negative indices.
If Q vanished the periodic sequence would have finite support.

Set

    J(X)=(1−X^C)(1−X^a)(1−X^b)(1−X^c)/((1−X^(ac))(1−X^(bc))),
    T(X)=X^K Q(X) J(X).

The polynomial J has degree C−K: the shared denominator roots are
cancelled twice. Thus T has support in [K−H,C+H], of width less than
C and contained in [0,L−1]. Multiply the generating series by 1−X^C.
The initial polynomial term ends before L. The remaining term is

    X^(sL) T(X) (1−X^L)/((1−X^(aL))(1−X^(bL))).

Hence the coefficients of T are exactly λ_z.

Fold T modulo X^C−1. Its frequencies divide ac or bc by the factor
J. In each fixed c slice its entries are additive on a by b.
If some residue modulo b were absent from the support, each slice
would have a zero column and would be independent of the a-coordinate.
Thus T would vanish at every ac-th root whose order divides neither
a nor c. At each such root J is nonzero by cancelling 1−X^(ac)
against 1−X^C. Since b is coprime to ac the other denominator is
nonzero. Therefore Q vanishes there as well.

Fold Q modulo X^(ac)−1. It is now additive on a by c. Its support
misses row zero and column zero since no gap is divisible by a or c.
It must vanish identically. Yet distinct signed gaps never coincide
modulo ac: for each gap h choose 0 ≤ i < c with h ≡ ia modulo c.
Then h=ia−jc with j positive, so ac−h=(c−i)a+jc is representable
and cannot be another gap. This contradicts Q nonzero and proves
the claim.

## Scope and a four-state check

Uniform n-step expansion is false for general synchronizing automata;
see [Berlinkov, Section 3](https://arxiv.org/pdf/0909.3790). For a
small direct check, take letters 0=(0,0,1,3) and 1=(3,1,3,2), images
listed from state zero. The shortest reset length is 7 (0010100).
The target {0,1,2} has shortest expanding length 5 (00101). Thus
the square bound 9 holds while uniform expansion fails.

Run 'python notes/check-separated.py' for the two exact breadth-first
searches and local polynomial regressions on 18 parameter orientations
and 264 gap impulses. These finite checks are not a formalization.
The proof is on paper, with no priority claim. It leaves comparable
coordinate sizes and the general conjecture unresolved.
