# Paying for inverse growth with stationary mass levels

Let A be a strongly connected synchronizing complete automaton on n >= 2
states. Choose strictly positive letter probabilities and a positive
stationary vector w. Thus the weighted average of the pushforwards
f_*w is w, where pushforward sums over fibres. Write W(S) for the sum
of weights on S, N for total mass and M for largest state weight.
An inverse step may lose states while gaining mass.

Let H_i span u_*w - w for words of length at most i, with H_0 zero.
Define C_i to be the set of **distinct** masses in [M,N) represented
by binary columns orthogonal to H_i. Put B=|C_0| and r=dim H_1.

**Level bound.** The reset threshold is at most

    sum_{i>=0} |C_i| <= B + sum_{j=2}^{n-r} min(B,2^j-2).

For integer weights one may replace B by N-M. More generally for a
fixed S of mass at least M use the potential

    F(S) = sum_{i>=0} |C_i intersect [W(S),N)|.

There is a word of length at most F(S) sending all states into S.
This potential depends only on linear spaces and subset sums. Computing
the exact sets can take exponential time.

## Why it pays

Write h_f=f_*w-w. The recursion H_(i+1)=H_1 + sum_f f_*H_i
follows by appending a letter. A stationary round forces stabilization.
Resets to every state exist by strong connectivity, so eventually
the span contains every N e_x-w and has dimension n-1. Thus r>=1
and dim H_i >= min(n-1,r+i-1) for i>=1. A space of dimension j
contains at most 2^j binary vectors by projection on j independent
coordinates. Discard both constants to get the displayed count.

For a proper target S let t be the shortest length changing its mass
under inverse image. A witnessing word f v has a suffix of length t-1
preserving mass. At the pullback by v some letter changes mass, so
some letter increases it, by stationarity and strict positivity of
the probabilities. Replace f by that letter to obtain a pullback T
of greater mass. Now W(S) occurs in C_0 through C_(t-1), so

    F(S) - F(T) >= t.

Iterate until the full set and start at a heaviest singleton. This
also shows why a hard target for ordinary cardinality need not be
expensive for the potential. There is no assertion that all stationary
vectors yield the conjectured bound.

## An improvement for weighted differences

Suppose every nonzero h_f is a scalar multiple of a difference of
two point masses. Join its endpoints in an undirected graph and let
b be the number of components. Then

    rt(A) <= b B - R(B,b),
    R(B,b) = sum max(0,B+2-min(2^u,(u+1)^2))
             over even u from 2 through min(b,floor(sqrt(B+2))).

One can substitute N-M for B for integer weights: the right side is
nondecreasing, since each of at most b-1 deductions grows by at most
one per unit. In particular b B - R(B,b) <= (n-1)^2 is sufficient.

Indeed the masks annihilating H_1 are exactly unions of components.
As in [the single-merge argument](merge-sizes.md), coarsen minimally
at each step so each letter takes every old block into one new block.
By the recursion the unions at step i are exactly the binary masks
annihilating H_i. Every block has the same mass as its preimage by
each letter, since it is a union of initial blocks. The chain ends
at one block and cannot pause.

At a drop from u to u-1 blocks let a,c be the merged masses.
The preimages of new blocks under any letter also group exactly
two old blocks. Their masses must be a,c since the multiset change
adds one a+c and removes a and c. Blocks of any other mass outside
{a,c,a+c} would therefore have forward invariant union, impossible.
Thus all union masses have form x a + y c with 0 <= x,y <= u
integers. This bounds the number of eligible masses by
min(2^u,(u+1)^2)-2 after removing zero and the total.

Charge B at level zero and once at each possible count 2 through b.
For each indicated even u, either u is skipped, its drop is single,
or u-1 is skipped. In the first and last cases a full B is available
and in the middle case the preceding count pays the deduction.
For u=2 a larger drop is impossible. The pairs of counts are disjoint.

## Example with growing mass excess

For m>=5 put n=36m^2 and L=n-m. States 0 through L-1 have weight 1
and the remaining m have weight 2. Let f cycle 0 through L in order,
fixing the rest. Let g send 0 to L and cycle L through n-1 in order,
fixing all other states. Then h_f=e_0-e_L and h_g=-h_f. Take equal
probabilities. The cycles meet at L, giving strong connectivity.
The initial identification 0 with L spreads around the first cycle
by f, then around the second by g. Hence the final partition has one
block, which already implies synchronization by the mass-growth proof
(the first changing length exists for every proper target).

Here b=n-1 and B=n+m-2, since the subset sums have no gaps. Charging
n-1 per mass exceeds the square by (m-1)(n-1). The first 2m even
indices through 4m save at least n/2 each since (4m+1)^2 <= n/2.
This pays the excess. This example compares estimates only.

## Background and verification

Stationary extension and counting distinct subset sums are established
techniques; see [Berlinkov and Szykula](https://arxiv.org/abs/1412.8363)
and [Gusev and Pribavkina](https://arxiv.org/abs/1511.09079) for related
eigenvector bounds. Here we filter the surviving masses at each depth,
combining [binary filtration](binary-filtration.md) with weighted merges.
No priority claim is made.

Run [the checker](check-weighted-levels.py) with Python 3.10+.
For n=2,3,4 it enumerates unordered distinct letter pairs and vectors
in {1,2}^n with minimum one, retaining strongly connected synchronizing
pairs stationary under equal probabilities. The counts are 3, 78 and
3396; respectively 3, 60 and 1728 pass the difference hypothesis.
Inverse subset BFS checks reset distances and the expansion depths.
Family weights and budget are checked for m=5 through 50. These tests
do not constitute proof-assistant verification. The number of distinct
stationary masses can be very large, and the difference hypothesis
is additional. The general conjecture remains open here.
