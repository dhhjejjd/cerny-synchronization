# Two exceptional inputs with a common image

**Theorem.** Let a complete synchronizing automaton have n >= 2p
states, p prime and p >= 11. A letter a cycles a set Y of size p.
Suppose two distinct points of Y go under b to the same point x
outside Y, and every other input in Q goes under b into Y. Then
the reset threshold is at most (n-1)^2. Extra letters are unrestricted.

This treats a two-input case beyond [one exceptional input](gate.md).
It does not require balance, a congruence, or a second cycle. The
shared image is important since only one point can fill a gap.
Words act in reading order.

## Costs and easy cases

If w maps Y into Y noninjectively, it costs at most

    (p-1)|w| + (p-2)(p-1)

to reset Y. Indeed the cyclic translates of its nonzero indegree
deviation span the zero-sum space by irreducibility of the prime
cyclotomic polynomial. Their pairings with any proper nonempty
target sum to zero and do not all vanish. Thus an inverse expansion
uses w followed by at most p-1 rotations, and the first singleton
can be chosen at a collision without rotation. This is the prime
cycle argument of [Steinberg](https://arxiv.org/abs/1005.1835).

It therefore suffices to find such a w of length at most 3p-2
and a prefix v sending Q into Y of length at most 4p-3. Indeed

    4p-3 + (p-1)(4p-4) = (2p-1)^2.

If x a^i enters Y for some 0<=i<p, take v=w=b a^i. Otherwise
write c_i=x a^i b in Y for 0<=i<p, allowing repetitions.

Identify Y with Z/p so a adds one. Denote the two exceptional
inputs by 0 and d after translating labels. Call two points
adjacent if their difference is d or -d. A pair of adjacent holes
in the Y part of an image contained in Y union {x} lets us enter
Y by rotating the holes to 0,d and applying b. This costs at most
p. Write M=Y minus Yb and m=|M|>=2.

If M contains adjacent points, this gives w starting with b of
length at most p+1. First apply b to Q, then reset Y using w.
At most two states remain. Any pair merges within binom(n,2)-1
letters here. Indeed at least two distinct pairs merge in one
letter since b has rank at most p-1. A shortest merging path visits
distinct unordered pairs before merging, only its last such pair
having distance one. The cost is at most

    1 + (p-1)(2p-1) + binom(n,2)-1 <= (n-1)^2

with equality at n=2p. This branch uses synchronization.

## Making adjacent holes

Assume M is independent in the adjacency cycle. Then m<=(p-1)/2.
Let N be its set of neighbors. There are at least m+1 since
M+d and M-d cannot coincide (translation by 2d is transitive).
Call a point of Y minus M unique if it has exactly one preimage
in Y under b. At most m-2 points there are not unique, by counting
the p-2 inputs. Thus at least three points in N are unique.

For any image contained in Y union {x}, if z is a hole in Y,
and t is the unique Y-preimage of y, choose j in [0,p-1] with
z+j=t modulo p. After a^j b the point y is missing unless c_j=y.
Also every point of M is missing except possibly c_j.

Let F count indices i with c_i in M. Let R be the union of the
holes in Y after b or after b a^i b starting on Y, for 0<=i<p.
Different holes in R can use different words. We have

    |R| >= r = p-m+2 - floor((p-F)/m).

Indeed M is already available. For each unique y outside M that
is unavailable, all m distinct rotations carrying some hole of M
to its preimage must have c_i=y. These sets of indices are disjoint
for different y. Add the possible m-2 nonunique points.

Select four unique neighbors y in N if possible, otherwise all
three. For each selected y and each z in R use the rotation j
above. This gives |R| distinct j for each y. We seek y and an
adjacent h in M both missing after this step. Each edge {y,h}
has a final aligning rotation k in [0,p-1]. To keep total cost
at most 3p-2 it suffices that j+k<=2p-5, since the word through
z costs at most p+1 and two copies of b remain.

Discard a candidate (y,j) if any of its edges violates this limit.
Distinct edges give distinct k, since the aligned edge is fixed.
Only k=p-1,p-2,p-3 can matter, discarding at most 3+2+1=6
candidates in total.

For each remaining candidate failure requires c_j=y or c_j to be
the only neighbor of y in M. For fixed j outside the F indices
this blocks at most one candidate. On the F indices it blocks at
most two. With four selected points there is a success because

    4r-6 > p+F.

With just three, |N|=m+1. In the cyclic order of step 2d, M is
a single interval, since |M union (M+2d)|=m+1. Consequently the
only neighbors in N having just one neighbor in M occur at the two
ends, incident to distinct points of M since m>=2. Each c_j now
blocks at most one candidate, and

    3r-6 > p.

For both inequalities drop the floor in r. The resulting lower
bound is concave in m, with endpoint values (p+F)/2 and
(p+5)/2 - 2(p-F)/(p-1). Thus r>=ceil(p/2) for p>=11,
giving the second inequality. At the endpoints four times the
lower bound minus p+F equals p+F and
10+(p-F)(1-8/(p-1)), respectively, both greater than six.

The successful word w starts with b, hence merges the two
exceptional inputs. The selected adjacent holes ensure Yw lies in Y.

## Entering from the full state set

If c_i is outside M for some i<=p-2 then Q b a^i b is contained
in Yb. Take v=b a^i w of length at most 4p-3, sharing the first
letter of w.

Otherwise F>=p-1. Start with Qbb, which misses at least one point
z of M since m>=2. Using a^i b from this fixed hole reaches every
unique hole outside M except possibly one, since at most one c_i
is outside M. Together with the m-1 or more initial holes, the
union of available holes has size at least

    m-1 + (p-m)-(m-2)-1 = p-m > p/2.

Among three unique neighbors in N choose two with distinct adjacent
points in M. This is possible since a single point has only two
neighbors. For each of the two chosen edges use all available holes
to choose j as before. The two edges are disjoint, so c_j can
block at most one of them per j. There are more than p candidates.
A successful pair of holes can now be aligned without discarding
any indices. Starting with bb and using at most three blocks
a^i b costs at most 2+3p <= 4p-3.

## Scope and checks

Run [check-twogate.py](check-twogate.py) with Python 3.10+ and
assertions enabled. It checks the numerical inequalities for odd
sizes 11 through 501 and searches concrete words in 1600 seeded
examples with p=11,13,17,23 and two cycles. In the adjacent case
it checks the short return and arithmetic, not synchronization.
In the other cases it checks the prefix and singular return directly.
The proof is not machine formalized. Distinct exceptional outputs
can fill two holes at once, and the argument does not give the
unrestricted conjecture.
