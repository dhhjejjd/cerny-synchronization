# How many nonlinear coordinates does the classical example require?

The [degree threshold](degree.md) gave a family requiring high
degree but only one nonlinear coordinate per size. Here the classical
Cerny family exhibits the opposite behaviour: quadratic coordinates
suffice, but many independent nonlinear directions are necessary.

We use the [global inverse-set test](global-cut.md). It assigns
vectors v(S) over a field to sets of sizes 2 through n-1. Start
with Q certified. A remaining set is ready if a one-letter inverse
image was already certified at the start of the round. Certify every
remaining vector outside the span of the nonready remaining vectors.
Stop at a certified letter fibre. Success in T rounds gives a reset
of length at most T+1 and T cannot exceed the initial rank.

For size k let F_k consist of the functions S -> l(v(S)) on the
k-sets as l runs over linear functionals. Let A_k be the space
of affine functions of the membership bits on this slice. Count

    b_k = dim F_k - dim(F_k intersect A_k).

This is the number of independent directions modulo affine functions.
Using many redundant linear coordinates cannot increase it.

## Results

Let n>=3. On states 0,...,n-1 use the cycle g adding one modulo n
and the letter f sending n-1 to 0 and fixing all other states.

**Sharp budget theorem.** Suppose the sizes have separate vector
spaces in a direct sum, with total initial rank at most n(n-2).
Every successful test satisfies

    b_k >= min(k,n-k)-1,        2<=k<=n-1.

Equality is attainable simultaneously over every field with
quadratic and affine coordinates. The minimum total is therefore

    floor(n^2/4) - n + 1.

**Without a budget.** Even allowing shared coordinates between sizes
and unrestricted total dimension, b_3>=2 is necessary when n>=6.
In particular one nonlinear coordinate per size is not universal
for this rule. The stronger per-size formula above uses separation
and the tight rank budget.

## Forced schedule at equality

The classical threshold is (n-1)^2. For completeness, follow inverse
images from a singleton s. Keep a rotating coordinate system by
adding the number t of inverse g steps so far to every physical
index. In these coordinates inverse g leaves the mask unchanged
and inverse f copies the bit at t to t-1 modulo n. To fill the
circle the first occupations of the other sites must occur in order
s-1,s-2,...,s-(n-1). Thus at least n-1 copies are needed. The first
uses t>=s and successive first occupations need at least n-1 further
rotations apiece. Equality in the length bound forces s=0, exactly
n-1 copies, and exactly n-1 rotations between consecutive copies,
with none at either end. This schedule works.

It follows that every successful test at the stated budget uses
exactly n(n-2) productive rounds. Trace a successful chain backwards
from its final fibre by taking a witnessing letter at each first
certification. No earlier round can be skipped, or there would be
a shorter reset. The chain therefore consists of the sets on the
unique inverse schedule above. In certification order it visits
sizes n-1 down to 2, spending n consecutive rounds on each size.
At each size the n sets are all cyclic intervals of that size.

The chain vectors are independent: upon certification a vector is
outside the span of all vectors still uncertified after that round.
With separate spaces, the n interval vectors at each size thus form
a basis of its entire vector span. No vector at a smaller size can
be certified early since it is in the span of the still unvisited
intervals at that size. This last statement uses the span *after*
a round, so also excludes a premature certification simultaneous
with the last round of a larger size.

## The affine obstruction

Number bits x_0,...,x_(n-1) starting at physical state n-1, then
0,1,...,n-2. Inverse f replaces x_0 by x_1. Inverse g shifts bits
to the left cyclically. Call x_(i-1)=0, x_i=1 a rise at i.

For t<min(k,n-k), the family of k-sets with no rise at positions
1 through t has full affine span on the slice, over any field.
Indeed the first t+1 bits are initial ones followed by zeros.
All prefix counts 0,...,t+1 are possible. Put L=n-t-1. When
L>=2 one can choose the prefix count so the tail contains between
1 and L-1 ones: its possible counts run from k-t-1 to k.
Exchanging tail positions shows that an affine form vanishing
on the family has identical tail coefficients (automatic if L=1).
Comparing successive prefix counts equates every prefix coefficient
to that common value. The form thus vanishes on every k-set.

In round t at size k, every set avoiding the first t rises is
still uncertified and nonready. Induct from round one. Its f
pullback is unchanged or smaller, and its g pullback avoids the
first t-1 rises. There is no earlier certificate at smaller size.
Consequently a linear functional separating the chain vector in
round t from the nonready span vanishes on this whole family.

Take the first m-1 such functionals at this size, m=min(k,n-k).
Their restrictions to the chain vectors are triangular with
nonzero diagonal: each kills all later chain vectors. They vanish
on the common family avoiding the first m-1 rises. Any linear
combination representing an affine function must therefore vanish on the entire slice, by the
affine obstruction. Independence gives b_k>=m-1.

## Matching coordinates

Use n coordinates on each size, with m as above:

* For 1<=t<m take (1-x_(t-1)) x_t.
* For m<=t<n take x_t if k<=n-k, and 1-x_(t-m) otherwise.
* At t=n take the constant one.

Process sizes in descending order and use coordinate t in round t
of that size. It suffices to show every as yet uncertified set with
that coordinate nonzero is ready. Postponing other certifications
is harmless since certifying more sets only shrinks the nonready
span. The first rise is ready by f and each subsequent listed rise
by g, which shifts it to the preceding position.

If k<=n-k, absence of the earlier rises and x_k=1 force a rise
at k: otherwise the first k+1 bits are all one. The next listed
bits follow by g. If k>n-k, absence of the first m-1 rises and
x_0=0 force the first m bits to be zero. Those are all the zeros,
so a rise at m follows. It is ready by g via the preceding rise
when m>1, and by f when m=1. Later zero tests follow by g.

In either case only the mask of k initial ones can remain at the
last round. Its g pullback has a one in the last position and a
zero at position k-1, so the preceding affine test has certified
it. This proves the upper bound. Summing m-1 gives the formula.

## A local obstruction even for shared spaces

Let n>=6 and grant all larger sizes than three for free. Focus on
sizes two and three. No pair can be certified until a triple
containing both first positions has been certified: the first pair
would need an f pullback of size three, with x_0=x_1=1.

Before any triple is certified, only triples with the first rise
can be ready. Suppose a first productive triple round occurs.
It supplies a nonzero functional on triples vanishing on all
triples without a first rise. After this round, provided no other
kind of triple has yet been certified, no pair has been certified
and every triple avoiding the first two rises is nonready. Its
g pullback lacks the first rise and its f pullback cannot help.
Any further productive triple round supplies a second functional
vanishing on this latter family, independent of the first since
the first kills every triple surviving its round. The common
family has full affine span by the preceding argument. Thus
b_3>=2 is necessary for that second round. With only one round,
the first two bits of every certified triple are 0,1. No pair
and hence no tracked letter fibre can be reached. This proves
the claim without using a direct sum.

## Checks and limitations

Run [the Python checker](check-nonlinear.py) with Python 3.10+.
For n=3 through 15 it searches the inverse subset graph from all
singletons, checks the affine ranks and the nonlinear count over
GF(2), and verifies each proposed coordinate against every remaining
mask in its round. At n=15 the threshold is 196 and the minimum
total nonlinear count under the separate tight budget is 42.
The arguments over arbitrary fields are paper proofs. No proof
assistant was used.

This describes a limitation of a certificate for a known extremal
family. It neither gives a counterexample to the Cerny conjecture
nor proves that a general feature selection exists.
