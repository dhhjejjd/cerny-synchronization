# The extra wait for a positive gain never increases with exposure depth

Let a complete automaton have n>=2 states. Write h_w for the vector
of indegrees of a word minus one, H_i for the real span of h_w
through length i, and C_i for their nonnegative cone. Words act in
reading order. Put H_0=0. Assume H_L is the whole zero-sum space for
some L. One can take L<=n-1: the recursion below cannot stall before
stabilizing. This assumption holds for strongly connected synchronizing
automata by taking resets to all states. No letter rank, partition or
permutation hypothesis is used.

For a proper nonempty target S write j(S) for the shortest length
changing its inverse size in either direction, E(S) for the shortest
length increasing it (possibly infinity). The first is finite by
the span assumption. Call E(S)-j(S) the extra wait.

## Propagation

**Lemma.** For each fixed size k the maximum extra wait among targets
of depth j(S)=i is nonincreasing in i, through the last occupied depth.
The same is true when taking all sizes together.

Choose a shortest changing word and pull S back by its last letter
when j(S)>1. The resulting T has the same size and j(T)=j(S)-1:
a shorter change for T would shorten the chosen word. Also
E(S)<=1+E(T). This proves the assertion, including that there are
no missing intermediate depths at a fixed size.

A certificate at just one depth t therefore suffices for every
deeper target. Here is a sufficient linear test for extra wait at
most e>=0 at depth t:

    H_t contained in C_(t+e) + H_(t-1).                         (1)

Indeed a mask at depth t annihilates H_(t-1) but pairs positively
with some signed vector in H_t. Thus some actual word in the cone
has positive gain on it. It suffices to test both signs of a basis
modulo H_(t-1) by linear feasibility.

**The inclusion itself propagates.** For a letter f, pushforward
sums coordinates over its fibres. The identity

    f_* h_w = h_(wf) - h_f

gives H_(i+1)=H_1+sum_f f_* H_i. Pushing a conic representation
through f keeps all word coefficients nonnegative and adds a
multiple of h_f in H_1. The old error space H_(t-1) maps inside
H_t. Thus (1) implies its successor with t increased by one and e
unchanged. This generalizes the removal of known frequencies in
[the reflection argument](projected.md) to successive word spaces.

For example assume every depth-one target expands within d and (1)
holds for some 2<=t<=L. Every target expands within

    max(d+t-2, L+e).                                            (2)

Below t use the depth-one bound after at most t-2 neutral steps.
At or above t use propagation. A bound of n in (2) gives the Cerny
square after one inverse collision and at most n-2 further expansions.

## Which depths cost a new step?

Take finite integer bounds b_i on the maximum extra wait at each
depth i. A depth-one bound supplies all of them initially. Replace
each by the smallest bound obtained through that depth. Define

    M_0=0,    M_i=max(M_(i-1),i+b_i).
    N_i = number of sizes k from 2 to n-1 with some k-element
          indicator orthogonal to H_i.

Then the automaton synchronizes and its threshold is at most

    1 + sum_{i=1}^L (M_i-M_(i-1)) N_(i-1).                    (3)

There is a singular letter by the span assumption. After the first
inverse collision, expand repeatedly. Each size is visited at most
once. A target of depth j costs at most M_j, and each increment up
to j can be charged to its size since the mask annihilates H_(j-1).
This proves (3). For i>1 each increment is zero or one. In
particular a large improvement at one depth can remove several
later levels from the bill.

With constant b_i this recovers the [binary filtration](binary-filtration.md)
count. One may use N_i<=min(n-2,2^(n-dim H_i)-2) by projecting
the orthogonal space injectively to independent coordinates and
deleting the two constants. When the orthogonal spaces are block
constant spaces the [drop bounds](drops.md) also apply to the
corresponding union sizes.

## A binary family with linear first delay and zero later delay

Let m>=4 and n=2m+1. The letter g cycles 0,...,2m-1 and fixes
z=2m. Define f by

    0 -> m+1,    m -> 1,    1 and m+1 -> 0,
    2 <-> z,     all remaining points fixed.

The common cycle and the exchange involving z give strong
connectivity. Write h=e_0-e_m=h_f. The word fg^m has imbalance
-h, so d=m+1 works. The singleton m needs exactly m+1: before
its backward path first reaches 0 there is no growth. From m the
inverse f kills it. From m-1 down to 1, inverse f fixes the point,
takes the detour between 2 and z, or sends 1 back to m. Inverse
g decreases the positive label by one and fixes z. Thus reaching
0 takes at least m steps and growth takes one more.

At depth two, g_*h=e_1-e_(m+1) and f_*h=-g_*h. The words fg and
ff give opposite signs modulo H_1 and span the new direction.
Hence (1) holds with t=2,e=0. Every target of depth at least two
expands at its first possible change.

For j=0,...,m-1 the words fg^j put all antipodal differences in
H_m. Push the difference at j=2 through f to get e_z-e_(m+2)
in H_4. Its successive g translates through exponent m-1 connect
z to one point in each antipodal pair. Thus H_(m+3) is full.
Already H_(m+1) connects z to m-2 such pairs, leaving at most
two pairs apart. A mask orthogonal to this space is a union of
groups of sizes n-4,2,2, so N_(m+1)<=4. One more translate gives
N_(m+2)<=2. Formula (3), using b_1=m and all later bounds zero,
now yields

    1+(n-2)(m+1)+4+2 = 2m^2+m+6 < (n-1)^2.

The first delay is linear even excluding singletons: for {m-1,m}
no point can reach 0 backwards before m-1 steps, so expansion
requires at least m. The comparison in (2) using L=m+3 with the
same delay m at every level would give m+3+m>n. These are upper
bounds and the family need not be extremal.

## Checks and scope

Run [the checker](check-delay.py) with Python 3.10+ and assertions
enabled. Exact inverse searches cover every unordered pair of
distinct letters giving a strongly connected synchronizing automaton
at n=2,3,4 (3,120,9324 pairs). At n=4, 3504 have positive maximum
first delay and zero maximum second delay with both depths present.
It checks the profiles by size and globally, (2) and (3), exact
family distances for m=4 through 7, and structural identities through
m=100. This is finite testing, with no proof-assistant formalization.

The propagation lemma is unconditional where the first change
exists. The quantitative criteria still require upper bounds on
the first and subsequent delays. In particular the proof does not
force a layer satisfying (1) with small e in general, and does not
settle the unrestricted conjecture.
