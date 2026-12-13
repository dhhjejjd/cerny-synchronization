# Binary expansion can precede real cone coverage by a linear gap

Let h_w be the indegrees of a word minus one and C_t the real
nonnegative cone of h_w for |w|<=t. Write H_1 for the span of the
one-letter imbalances. Words act in reading order. A target expands
when its inverse image strictly increases in size.

The [reversible direction test](bridge.md) with B=0 would imply
that C_n is the entire zero-sum hyperplane: each extra letter grows
the certified space until it is full. With B=H_1 the analogous
necessary consequence is that C_n+H_1 is full. We separate these
requirements from expansion of all proper nonempty subsets within n.
We also give a way to use binary restrictions at shorter deadlines.

## An exact family

Let n=2m, m>=2. The permutation g cycles 0 through 2m-2 in order
and fixes z=2m-1. The other letter f maps 0,...,m-2 and 2m-2 to z,
and all other states to 0. The automaton is strongly connected.

**Theorem.** The shortest reset has length m+1. The worst shortest
expansion at size k is

    2m-k    for 1<=k<m,
    3m-k    for m<=k<2m.

Thus all binary targets expand within n, sharply. The first t for
which C_t is the whole zero-sum space is 3m-1.

**Proof.** The first f produces equal masses m at 0 and z. Until
a reset, the mass distribution remains m at z and m at a cycle
point i. The letter g advances i and f either restores the pair
0,z or resets to 0. The first possible reset is fg^(m-1)f.
After a reset, f returns the singleton to 0 or z. The first reset
to i on the cycle therefore costs m+1+i, and to z costs m+2.
A noncollapsed pair z,i first occurs at length 1+i.

For k<m it suffices to hit one point of the target with a pair.
A target containing z costs one. Otherwise its least cycle index
is at most 2m-1-k. For k>=m and z absent, a reset into the target
is necessary and sufficient. The same index bound gives 3m-k.
If z is present, hitting one of the k-1 cycle sites with a pair
suffices at cost at most 2m-k+1. In both ranges the last k cycle
sites attain the stated worst case: the first reset into them is
m steps later than the first pair hitting them. Charging all sizes
from 2 onward after one collision gives 3m^2-3m+2, an expansion
budget only, far above the actual reset length.

Now take v=e_(2m-2)-e_z. Its pairing with a permutation imbalance
is zero and with every pair imbalance is nonpositive. It is also
nonpositive on every reset before the first reset to 2m-2. Thus it
separates C_(3m-2) from the full space. At length 3m-1 there are
resets to every point, and their imbalances span the hyperplane
and sum to zero. This proves the claim. In particular there is no
deadline satisfying the square criterion of the bridge theorem
with B=0 on this family. We do not rule out other choices of B.

## Even after discarding the letter space

On seven states take letters in image-list notation

    g = (0,6,1,4,5,3,2),
    f = (6,0,2,6,6,0,4).

The g cycles are {0}, {1,6,2}, {3,4,5}; the f edges connect them
strongly. The exact worst expansion lengths by increasing target
size are 4,3,6,6,3,3. Yet v=e_3-e_1 annihilates H_1 and has
nonpositive pairing with every imbalance through length seven.
It has positive pairing at length eight. Thus even B=H_1 cannot
give the bridge theorem's uniform n-step certificate here. This
is a finite counterexample to automatic coverage, with no claim
about all possible earlier tests.

For reproducibility, start with the all-ones distribution. At each
round sum the entries on each letter fibre and retain each resulting
distribution only at its first appearance. This is exact because
the distribution determines all successors. At rounds 1 through 8
the cumulative counts including the initial distribution are
2,4,7,12,19,32,47,68. Check the dot products after subtracting
one from every entry and test each of the 126 proper nonempty
masks. The linked checker uses integer arithmetic throughout.

## A size-specific test allowing losses

Here is an alternative for any complete automaton. Fix a size k,
a deadline c>=1 and a field, for example the field of two elements.
Let U consist of the k-element masks having no expansion through c.
The membership and size tests are ordinary integer comparisons.
Only the following linear calculations use the chosen field.

Let V_0 span U. For each letter f let D_f span the masks in U
whose pullback by f has size strictly less than k. Write P_f for
linear pullback of columns, and iterate

    V_(i+1) = V_i intersect all (D_f + P_f^(-1)(V_i)).

Here the inverse means the linear preimage of a subspace; f need
not be invertible. Any k-mask still without expansion through c+i
belongs to V_i. Indeed at the next round each letter either causes
a strict loss, covered by D_f, or preserves size and leads to a
mask still unresolved through c+i. This proves the inclusion by
induction. The loss term prevents a size-changing pullback from
being treated as another k-mask.

As soon as V_i misses U, expansion at size k costs at most c+i.
The test either succeeds within dim V_0 rounds or stabilizes
inconclusively, by strict dimension descent. Superspaces of V_0
and D_f also give valid upper tests. One may omit letters from
the intersection. If every size 2 through n-1 has a bound c_k
and some letter is singular, repeated inverse growth gives reset
length at most 1+sum c_k. No full real cone assumption enters.

For the even family choose c=m+1 and use just g for k>=m.
Every remaining mask omits z and 0: z-containing masks already
expand by the pair bound and there is a reset to 0. Thus V_0 may
be taken to vanish on these two coordinates. Since D_g=0, V_i
vanishes on z and 0 through i (until the cycle is exhausted).
At i=2m-1-k fewer than k positions remain. The resulting price
is exactly 3m-k. This works over every field and does not require
enumeration of U for this family.

## Checks and limits

Run [the checker](check-binary-cone.py) with Python 3. It checks
the distribution types and first reset times for 2<=m<=40, all
binary prices for 2<=m<=7, and the seven-state example. It also
tests the subspace inclusion at deadlines one and two on all
unordered distinct pairs of letters at n=2,3,4, including inputs
which do not synchronize. These finite checks are not a formal
verification. The test can require exponentially many masks and
can stabilize before success. A general square bound remains open.
