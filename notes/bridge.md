# Counting reversible directions modulo an earlier test

Consider a complete automaton on n>=2 states. For a word w let h_w
be its indegrees minus one, H_i the real span of the h_w through
length i, and C_i their nonnegative cone. Use reading order and
write f_* for pushforward, summing over the fibres of a letter.
An indicator pairs with h_w to give the change of its inverse size.

Assume the eventual word span is the full zero-sum space. This is
automatic on strongly connected synchronizing inputs by resetting
to each state. No rank or permutation hypothesis is needed.

## A two-stage bound

Choose a subspace B of the zero-sum space. Assume that any target
whose indicator is not orthogonal to B expands within D letters.
This condition is vacuous for B=0. Fix c>=1 and set

    K = C_c + B,        W = K intersect (-K),        r = dim W.

Thus W is the subspace of directions available with both signs
after allowing arbitrary errors in B. In particular B is in W.
Require

    H_1 contained in W,        f_* B contained in W for every f.   (1)

**Theorem.** Every proper nonempty target expands within

    max(D, c+n-1-r).                                             (2)

If D<=n and r>=c-1 this proves the Cerny bound. More generally
write b=max(c,D), and start with W_0=W. Iterate

    W_(i+1) = W_i + sum_f f_* W_i.

Let N_i count the sizes from 2 to n-1 of binary columns orthogonal
to W_i. Then the reset threshold is at most

    1 + (n-2)b + sum over b-c <= i < n-1-r of N_i.              (3)

One can use any certified subspace of W satisfying (1) in place
of W. The test needs only both signs of a basis, not a description
of all faces of the cone.

**Proof.** For each i we have

    W_i contained in C_(c+i) + B.

Indeed push a representation through a letter f. The identity
f_*h_w=h_(wf)-h_f leaves all word coefficients nonnegative.
The correction is a multiple of h_f plus a vector of f_*B.
By (1) the entire correction lies in W, hence can be represented
again at cost c modulo B. Costs here are maxima of lengths in a
conic sum, not lengths of concatenated certificates.

Each proper W_i grows strictly: stabilization gives an invariant
subspace containing H_1, hence all word imbalances by the same
identity. Thus W_(n-1-r) is full. On a mask orthogonal to B
that detects W_i, choose a vector in W_i with positive pairing.
Some actual word through length c+i must have positive gain.
This proves (2). In particular synchronization follows. A singular
letter exists by the span assumption.

For (3) take one inverse collision and grow repeatedly. A cost
above c+i>=b is possible only at a size counted by N_i. Charge
each size once, even if skipped. This proves the formula. As in
[the binary count](binary-filtration.md), one may replace N_i by
min(n-2,2^(n-r-i)-2) in the stated range.

## Choosing the earlier test

With B=H_(t-1), condition (1) amounts to H_t contained in W by
the word recursion. The [delay argument](delay.md) supplies D:
for t>=2 a bound d on expansion at first change depth one gives
D=d+t-2. For t=1 take B=0 and D=0. The point of (2) is to count
directions outside H_t available at the same deadline, even if
there is no improvement in the one-step growth estimate.

For example if all letter imbalances are multiples of a nonzero
point difference e_y-e_x and a permutation letter takes x to y
on a cycle of length c, append its first c powers (starting at
zero) to a detecting letter. These imbalances go around the cycle
and sum to zero. They span c-1 dimensions, all available with
both signs. Thus B=0 suffices, even when the cycle is proper.
The same reasoning applies when the permutation takes y to x.

## A family where taking the quotient matters

Let m>k>=3 and n=2m+k. There are states 0,...,2m-1 and k further
states z_0,...,z_(k-1). The letter g cycles the numbered states,
and b cycles the z states, in order. Define f and a by

    f: 0 -> m+1, m -> 1, 1 and m+1 -> 0, exchange 2 and z_0.
    a: 0 -> z_1, m -> z_0, z_0 and z_1 -> 0.

All unspecified inputs are fixed. Both singular letters have
imbalance h=e_0-e_m. Take B=span(h). Appending g^m to f gives
-h, so D=m+1 works.

In fact the singleton m needs m+1 letters. To obtain a positive
coordinate at m in a word imbalance, some occurrence of h must
send its positive site 0 to m under the remaining suffix, by
expanding the pushforward recursion. This takes at least m steps:
on 1,...,m the only entrances to the interval from outside it
land at 1 or 2, with 2 requiring at least two steps from 0.
Inside the interval no letter increases a label by more than one
while staying inside. The word fg^m attains the bound. Hence at
c=k+1 the ordinary cone cannot contain -h.

Modulo B the words fg and ff give opposite signs of
u=e_1-e_(m+1). Also the words fa followed by b^j for 0<=j<k
give e_(z_(j+1))-e_(z_j) modulo B, with indices cyclic. The
latter sum to zero and span k-1 dimensions. Together with h and
u we may take r=k+1 at c=k+1. These directions contain H_2
since the four letter images of h are -u,u,the first cycle edge,
and h respectively. In contrast H_2 itself has dimension only 3.

For completeness the eventual span is full. Translating h by g
gives all antipodal differences. Pushing e_2-e_(m+2) through f
gives e_(z_0)-e_(m+2). Its g translates connect all numbered
states to z_0 and the cycle edges connect the remaining states.
Thus (2) gives expansion within n-1 and reset length at most
1+(n-2)(n-1). This is an upper bound only.

## Checks and limits

Run [the checker](check-bridge.py) with Python 3. It tests 231
family members for 4<=m<=24 and 3<=k<m, including ranks and
the distance from 0 to m. Full inverse subset searches for n<=16
give the following independent checks.

| m | k | n | Maximum expansion length | Reset threshold |
|---|---|---|---|---|
| 4 | 3 | 11 | 5 | 21 |
| 5 | 3 | 13 | 6 | 26 |
| 5 | 4 | 14 | 6 | 29 |
| 6 | 3 | 15 | 7 | 29 |
| 6 | 4 | 16 | 7 | 33 |

These finite checks do not formalize the proof. The earlier
[drop checker](check-drops.py) also received a pivot-loop correction:
after eliminating a pivot it now reads the updated row for the next
column. Its rerun gives the same counts and savings.

Neither the early expansion test nor the required dimension at
a short deadline is proved automatic. The general conjecture
remains open here.
