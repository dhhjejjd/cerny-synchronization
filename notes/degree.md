# A sharp degree threshold for inverse-set certificates

The [global dimension test](global-cut.md) assigns a vector v(S)
to every target S with 2<=|S|<n. Initially Q alone is certified.
An uncertified set is ready when some one-letter inverse image
is already certified. In each round certify all remaining vectors
outside the span of the nonready uncertified vectors. Stop at a
certified letter fibre. Success at initial rank R gives a reset
of length at most R+1.

Call the degree at most D if on each size separately every coordinate
is a polynomial of degree at most D in the membership bits. The
polynomials may depend on the automaton and size. Even the choice
of field is free. The degree restriction is on the vectors, not
on the tests used to decide readiness.

**Theorem.** For n=4d, d>=1, there is a strongly connected binary
automaton of reset threshold ceil(log_2 n) for which:

* Degree at most d fails over every field regardless of dimension,
  even allowing separate coordinates for different sizes.
* Degree d+1 succeeds over the rationals with at most n coordinates
  per size, just one of them nonlinear. Thus it fits the total
  dimension n(n-2).

In particular neither all directed pair tests nor the full linear
span of all quadratic features can suffice universally (take d>=2).
The result concerns this specific readiness and span rule.

## A barrier unaffected by the number of features

Partition Q into R and B of size 2d each. Suppose every letter
is a permutation or has image in R with all fibres of size at
most two. For any tracked size k<=2d, write a=|S intersect R|.
If a<=d, every inverse image has size at most 2d. Hence before
the first certification in sizes 2 through 2d, all such S are
nonready. Inverse images of size zero or one are never certified.

On the k-slice, the vectors at these nonready sets already span
all vectors of degree at most d in the following sense:

    span{v(S) : |S|=k, a<=d} = span{v(S) : |S|=k}.

Indeed, for a>d select d+1 occupied positions of R and d+1 vacant
positions of B. There are 2d-k+a>=a vacant positions available.
Match them into d+1 disjoint pairs and independently swap each
pair or leave it alone. All resulting sets have size k. In the
swap bits each original coordinate is affine, so the alternating
sum over the cube vanishes for each polynomial of degree at most
d: every monomial misses a bit. The coefficient of the unswapped
vertex is a unit even in characteristic two. Every other vertex
has smaller a. Induct on a to prove the equality.

Consequently there can be no first certification at these sizes.
Every tracked letter fibre has size two, so the test cannot succeed.
This argument still works if **all** larger tracked sizes are
given for free. It applies even if the features use coordinates
shared across sizes.

## One nonlinear coordinate per size

Here is a general sufficient construction. Work over the rationals.
Write h_f for the indegrees of f minus one. Assume the word
imbalances eventually span the zero-sum space, as holds for every
strongly connected synchronizing automaton by resetting to every
state. Suppose whenever a tracked set admits a one-letter loss
but no one-letter gain, there is a size-preserving one-letter
pullback to a set admitting a one-letter gain.

For each size k use its own summand with n-1 coordinates of
the centred mask n 1_S-k 1 (omit one coordinate since they sum
to zero) and one more coordinate p_k(S) which is nonzero exactly
on sets admitting a one-letter gain. This last coordinate can
always be the truth value of that predicate. The following proof
does not require a low degree representation of the truth value.

If the iteration stalled, take the largest remaining size k.
Every set there admitting a one-letter gain is ready since all
larger sets are certified. Its extra coordinate separates it from
all nonready sets of that size. Thus none remains at a stall.
Now all remaining sets of that size admitting a one-letter loss
are ready by the hypothesis. All nonready sets there are neutral
under every letter. A strict loss is detected by pairing the
centred mask with the appropriate h_f, separating it from their
span. Hence at a stall all remaining k-sets are neutral.

Their centred masks span a nonzero space V generated already by
the nonready ones: otherwise some remaining vector is outside the
nonready span. Every pullback of a nonready k-set still belongs
to the remaining k-sets by neutrality and nonreadiness. Thus V
is invariant under all letter pullbacks, including on the centred
masks since constants pull back to constants. Every element of V
has sum zero. Its pairing with every word imbalance is zero too,
by taking the sum after pullback. This contradicts the eventual
span assumption. Hence there is no stall and the dimension budget
gives the square. This construction concerns certificates. The
reset bound under the stated two-step hypothesis also follows
from the [earlier delay argument](delay.md).

## Matching family

Take the states 0,...,4d-1, let m=2d and let R consist of the
first m states. Use

    f(x)=floor(x/2),       g(x)=x+m modulo 2m.

Every fibre of f over R has size two and g exchanges the halves.
The word f repeated ceil(log_2 n) times resets. No shorter word
can do so since each letter increases the size of a singleton
under inverse iteration by a factor of at most two per step
(the same bound holds for all sets). From 0 one can reach every
floor(n j/2^t) for 0<=j<2^t: apply f to the previous list and
optionally follow by g for the second half. When 2^t>=n these
values cover Q. This proves strong connectivity.

At size k a gain is exactly 2a>k and a loss is exactly 2a<k.
After g the count becomes k-a, so every loss meets the two-step
hypothesis. For the extra coordinate use, with ordinary binomial
polynomials over the rationals,

    k<=m:  binom(a, floor(k/2)+1),
    k>m:   binom(m-k+a, m-ceil(k/2)+1).

The arguments count occupied R sites and vacant B sites respectively.
Each coefficient is nonzero precisely for a gain. Each lower
index is at most d+1. This proves the matching upper bound.

## Verification

Run [the checker](check-degree.py) with Python 3.10+ and assertions
enabled. On each size up through m it compares the ranks of the
restricted and full degree-d evaluation matrices over the two-element
field. The upper test uses exact integer elimination, processing
sizes in descending order and postponing smaller sizes until needed.
Postponement is valid because adding certified targets can only
shrink the nonready span. The first fibre time includes the final
letter in the table.

| n | Ranks at sizes 2 through m, identical on both domains | Sequential certificate length | Actual threshold |
|---|---|---|---|
| 4 | 4 | 4 | 2 |
| 8 | 28, 28, 28 | 15 | 3 |
| 12 | 66, 220, 220, 220, 220 | 28 | 4 |
| 16 | 120, 560, 1820, 1820, 1820, 1820, 1820 | 38 | 4 |

Reachability and the reset word are also checked for 1<=d<=100.
These computations are finite regression tests. The field-independent
lower bound is a paper proof. There is no proof-assistant formalization.
The example separates degree from dimension. It does not rule out a
universal choice of n higher-degree coordinates per size and does
not settle the general Cerny conjecture.
