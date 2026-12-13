# Charging only the sizes left in the imbalance filtration

This argument uses neither reflections nor a permutation group.
Let a complete automaton have n ≥ 2 states. Write h_w for the
indegrees of a word w minus one, and H_i for the rational span of
all h_w with |w| ≤ i. Put r=dim H_1. Assume the eventual span is
the full sum-zero hyperplane. This is automatic for a strongly
connected synchronizing automaton: a reset followed by paths gives
a reset to every state, and their imbalances span that hyperplane.

Call a target exposed if **some letter changes its inverse image
size in either direction**. Suppose every exposed nonempty proper
target strictly expands by inverse image within d letters.

**Theorem.** Under these hypotheses the automaton synchronizes, with
reset threshold at most

    1 + (n−2)d + sum_{j=2}^{n−r} min(n−2, 2^j−2).             (1)

In particular the Černý bound follows whenever

    (n−2)(d−r−1) ≤ sum_{j=2}^{n−r} max(0,n−2^j).             (2)

For n ≥ 3 it suffices that d ≤ r+max(1,b−2), where
b=min(floor(log₂ n),n−r).
The threshold bound also holds with (n−2)d replaced by the sum
over k=2,...,n−1 of individual exposed-target bounds d_k. Take
d_k=0 if no target of that size is exposed.

The hypothesis on d can be tested without computing arbitrary
expansion times when, for instance, the negative of each letter
imbalance belongs to the cone of word imbalances through d.
A negative one-step gain then guarantees a positive gain for at
least one word in the representation. This is only a sufficient
test, as the theorem requires the implication on binary masks alone.

## Proof

The [word imbalance recursion](word-growth.md) gives

    H_(i+1) = H_1 + sum over letters f of f_* H_i,

where f_* sums over fibres. Indeed h_(wf)=f_* h_w+h_f. A stationary
round forces permanent stabilization. Thus r ≥ 1, and for i ≥ 1
the dimension is at least min(n−1,r+i−1).

For a proper nonempty target S, let j be the first length for which
its indicator is not orthogonal to H_j. Such a length exists by the
eventual span hypothesis. This is the shortest word length changing
the inverse image size. Write a witnessing word in reading order
as f v with |v|=j−1. Pulling S back by v preserves its size k,
and the resulting target is exposed by f. Even if f shrinks it, we
can now prepend an expanding word of length at most d_k. This
proves expansion within j−1+d_k. In particular a size with no
exposed targets cannot occur: starting with any target of that size
would produce one by this argument.

We have proved synchronization by repeated inverse growth. A singular
letter exists, so start at a singleton with a one-step inverse collision.
For each later size charge d_k once, even if skipped. The extra
unit at level i ≥ 1 is needed only if the target indicator lies
in the orthogonal complement of H_i. Let N_i count the distinct
sizes from 2 to n−1 of binary columns in that complement. Then

    threshold ≤ 1 + sum d_k + sum_{i≥1} N_i.                 (3)

A rational space of dimension u contains at most 2^u binary columns:
some u coordinate projections together are injective on the space.
Here both constant binary columns are present, so

    N_i ≤ min(n−2, 2^(n−dim H_i)−2).

The complement contains just the constants by i=n−r. Summation
gives (1), and comparison with 1+n(n−2) gives (2). For the simpler
sufficient condition take b as in the statement. For b ≤ 2 the left
side is nonpositive. For b ≥ 3 the terms j=2 through b alone give
(b−1)n−2^(b+1)+4 ≥ (b−3)n+4. This covers
the left side for d ≤ r+b−2.

## A binary family with logarithmic delay

For m ≥ 2 take n=2^(m+2) and states 0,...,n−1. Let g cycle the
first 2m states in order, fixing the rest. The letter f cycles
0,2m,2m+1,...,n−1 in that order, sends m to 0, and fixes all
remaining points. The only nonzero letter imbalance is e_0−e_m.
Thus r=1, and f followed by g^m gives its negative. The exposed
bound d=m+1 is exact: the singleton m cannot expand sooner.
Its inverse path under g reaches 0 after m steps. Earlier use of
f either empties the singleton m or fixes a point from 1 through
m−1. Only 0 has more than one preimage under f.

The eventual span contains f_*(e_0−e_m)=e_(2m)−e_0 and its g
translates, connecting 2m to every state in the first cycle.
Further pushforwards of that difference by f connect successive
states on the remaining cycle. All differences on a connected
graph span the full sum-zero space. Thus synchronization is a
consequence of the theorem here.

The plain dimension bound charging every size through the last
level gives 1+(n−2)(d+n−r−1), exceeding the square. In (2) the
saving from the binary count is (m−1)n+4. Consequently (1) gives

    threshold ≤ (n−1)² − 2m − 2.

This example compares the two counts. It makes no assertion that
the bound on the family is optimal or previously unknown.

## Verification and limitations

Run [the checker](check-binary-filtration.py) with Python 3.10+.
It compares shortest reset and expansion lengths from inverse subset
BFS with the filtration estimates for every unordered pair of distinct
transformations giving a strongly connected synchronizing automaton
in degrees 2,3,4 (3, 120 and 9,324 pairs respectively). It checks
the family parameters m=2 through 10 separately. No proof assistant
was used.

The argument extends the size accounting in the
[skipped-level note](skipped-levels.md) to ordinary word spaces.
The main remaining issue is to bound the cost of changing a negative
first gain into positive expansion. Full eventual span alone does
not provide the short exposed-target bound in (2). No general
resolution or priority claim is made.
