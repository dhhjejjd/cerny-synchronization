# Shared features: a local lower bound and an exact scheduling rule

Use the [global inverse-set test](global-cut.md). On a complete
automaton with n>=3 states, assign a vector to each set of size 2
through n-1. Initially Q alone is certified. An uncertified tracked
set is ready if some one-letter inverse image is already certified.
Each round certifies all remaining vectors outside the span of the
uncertified nonready vectors. The goal is a certified letter fibre.
We allow vectors at different sizes to share coordinates.

Write F for the space of functions on tracked sets obtained by
applying linear functionals to the vectors. Its dimension is the
initial rank. Let A be the functions affine in the membership bits
on each size separately. Use F_k,A_k for restrictions to size k.
Distinguish

    b_k = dim F_k - dim(F_k intersect A_k),
    b   = dim F   - dim(F intersect A).

One direction counted in b may contribute at several sizes.

## The local count survives arbitrary sharing

**Theorem.** For the classical Cerny automaton, every successful
test, over any field and with no rank bound, satisfies

    b_k >= min(k,n-k)-1       for 2<=k<=n-1.

The [earlier construction](nonlinear.md) attains every bound at
once with rank n(n-2). Thus the minimum of the sum of the local
counts stays floor(n^2/4)-n+1. This does not by itself give the
same lower bound on b.

Use the bit ordering of the earlier proof. Inverse g shifts bits
to the left by one cyclically. Inverse f copies x_1 into x_0.
Index bits from 0. An interval is a cyclic run of ones. Both
inverse steps preserve intervals, allowing the empty and full
sets. The only tracked letter fibre is the interval starting at
0 of length two.

**Forced visits without a time limit.** Trace any successful chain
back from this fibre by inverse steps to Q. When an interval grows,
it must start at 1 and inverse f makes it start at 0. An inverse f
decrease removes the last one at position 0 and leaves the start
unchanged. Thus from the first entry to size k at start 0 until
the first entry to size k+1, consider the last visit to size k at
start 0. A detour below k would have to re-enter at start 0. Hence
the chain must traverse all starts 0,n-1,...,1 at size k before
growing. Equivalently, in certification order all n intervals
must occur, with starts 1,2,...,n-1,0. This also orders their first
certifications: for any interval already certified, follow its
own witness chain to Q. Before growing for the first time it must
pass the earlier starts, since decreasing and returning first
requires a visit to 0. More explicitly, a decrease is possible
only at start n-k+1. A return to size k then starts at 0, from
which all earlier starts must be traversed on the way to 1.
Each witness step strictly decreases certification time.

Fix a size k and count only rounds certifying at least one new
k-set. Call these local rounds. In local round t an interval of
index greater than t in that order is still nonready. Otherwise
a certificate of readiness would give an inverse path through all
preceding intervals already certified, requiring more earlier local
rounds than available.

**Flat prefixes.** At local round t every k-mask constant on its
first t+1 bits is nonready and still uncertified. Induct on t:
inverse f fixes it and inverse g leaves a prefix of t equal bits,
which was not certified through local round t-1. Rounds without
any new k-set cannot change either of these facts.

Put m=min(k,n-k). For the first m-1 local rounds choose one newly
certified k-set per round and a separating functional at that round.
Their restrictions to the k-slice are independent by triangularity:
each kills all later chosen vectors but detects its own. They all
vanish on masks constant on the first m bits and on intervals
starting at m,m+1,...,n-1,0.

Suppose k differs from n/2. An affine function vanishing on this
common family has equal coefficients on the tail positions m
through n-1. Indeed for k<n/2 take a zero prefix and vary the
k ones in the tail. For k>n/2 take a one prefix and vary the
k-m ones in the tail. In both cases the tail count is strictly
between zero and its length, so single exchanges suffice.

For each r from 0 through m use the interval of length k ending
at position r-1 modulo n. It starts at n-k+r modulo n, hence
belongs to the listed family. It has r initial ones, then zeros
through the end of the prefix, and k-r ones in the tail. Comparing
successive values shows every prefix coefficient equals the common
tail coefficient. The affine function vanishes identically on the
slice. Thus the chosen m-1 functions remain independent modulo A_k.

For n=2k, the n interval vectors are independent by the forced
visit order and separation from later vectors. The restrictions
of affine functions to the n intervals have dimension at most k+1:
opposite intervals are complementary and the sums of their values
are constant across the k pairs. Hence b_k>=n-(k+1)=k-1, including
in characteristic two. This proves the theorem.

## Global cost as a scheduling problem

**Theorem for arbitrary complete automata over an infinite field.**
Fix an initial rank budget R. The smallest possible b among successful
shared tests of rank at most R equals the fewest unrestricted rounds
in a successful schedule of at most R rounds. Infeasibility on both
sides counts as infinity. There are two choices each round:

* An affine round certifies all remaining sets separated from the
  nonready ones by a function of A vanishing on the nonready ones.
* An unrestricted round certifies every ready set.

The sets of nonready masks are always taken at the start of the
round. The affine computation separates by size. The theorem also
works with any fixed baseline function space in place of A.

**From vectors to a schedule.** Let F_i consist of functions of F
vanishing on every set still uncertified after round i. Then F_0=0.
Each new set is detected by some member of F_i: its separating
functional vanishes on the nonready sets and therefore also on
the span that contains every surviving vector. Thus F_i grows
strictly in each productive round. If the image of F_i modulo A
has not grown, each such functional differs from one in F_(i-1)
by a function of A. Subtracting that earlier function preserves
its evaluations on all sets still under consideration at the
start of the round. An affine round suffices. On image growth use
an unrestricted round. There are at most b such rounds and at
most R rounds altogether. Certifying extra sets only enlarges
future readiness and weakens vanishing constraints, so this
schedule may safely run ahead of the original test.

**From a schedule to vectors.** At each affine round choose one
function of A vanishing on the nonready sets and nonzero on all
the newly certified sets. Such a choice exists because each new
set excludes a proper hyperplane of the allowed function space,
and finitely many proper hyperplanes cannot cover a vector space
over an infinite field. At an unrestricted round take the indicator
of the newly certified family. Use these functions as coordinates.
The vector test certifies at least the scheduled sets by induction.
It has rank at most R and at most one additional direction modulo A
per unrestricted round. Only this direction of the proof needs
the infinite field assumption.

## Exact finite comparison

For the classical family over the rationals at R=n(n-2), the
minimum b from the two-choice search is as follows.

| n | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| b | 0 | 1 | 2 | 4 | 6 | 9 | 12 | 16 | 20 | 25 | 30 | 36 |

Each equals the sum of the local minima. Equality for arbitrary n
is proved in [Exact cost](exactshare.md). The search keeps the certified family and the
cost in unrestricted rounds. At equal elapsed time a certified
superset with no greater cost dominates by monotonicity. The
forced interval order requires n(n-2) rounds and fixes one required
interval per round, so branches missing that deadline are discarded.
Affine separation uses integer elimination over the rationals:
on a fixed positive size the constant is already in the span of
the membership coordinates.

Run [the checker](check-shared.py) with Python 3.10+. Pass 14 as
the command-line argument for the full search (default 12). It
also tests the local affine ranks in characteristic two through
degree 15. These are finite checks, not a formalization. The
algorithm can require exponential storage. The schedule equivalence
does not supply a successful schedule within the square in general.
