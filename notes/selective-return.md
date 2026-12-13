# Selective return to a set of states

Let a complete synchronizing automaton on n states have a set H of
k >= 2 states, with m=n-k. Assume:

1. There is a retraction pi from Q to H (pi fixes H), and letters
   fixing H pointwise and preserving pi, under which every state
   has a path to H. Call these the return letters.
2. Some letter acts as a k-cycle on H. Its action outside H is free.
   All additional letters are unrestricted.

The return letters need not admit a common bound on the time taken
by **every** return sequence to enter H. We only choose paths.
There is no stationary weight condition.

Put j=min(m,t) and C(t)=jm-j(j-1)/2. Then

    rt <= C(m) + sum_{s=1}^{k-1} (n+k-2+C(s+1)).              (1)

In particular the Cerny bound holds if n >= k^2+3k.
The reason for s+1 in (1) is that a projected gain needs to be
realized only on the inputs witnessing that gain. The projection
itself need not be available at unit cost or even as a letter.

## Routing a selection

With r distinct selected states still outside H, some selected state
has distance at most m-r+1 to H using return letters. On a shortest
path from a nearest selected state all internal states are unselected
and distinct, giving this count. Follow the path. The number still
outside drops by at least one, and states already in H stay put.
Starting with at most t states costs at most C(t). Their final
positions equal their original labels under pi. Mergers do not
change this assertion.

## Expansion on H

Write c for the cycle letter, and read words from left to right.
Let S be any target in Q with |S intersect H|=s between 1 and k-1.
For 0 <= i < k consider the columns

    v_i(x) = 1_S(c^i(pi(x))) - s/k.

They sum pointwise to zero and are nonzero. Their sums over H are
zero. Let d be their span dimension. Some word u of length at most
n-d and some i give a positive sum of v_i(u(x)) over x in H.
Indeed take the cumulative spans of pullbacks through successive
lengths. They start at dimension d. While contained in the hyperplane
of zero sum over H they must grow strictly: stabilization would give
invariance under every letter, whereas a reset pulls v_0 back to a
nonzero constant. Thus within n-d steps some sum is nonzero. For
that same u the sums over i add to zero, giving the desired sign.

Select s+1 inputs x in H whose images u(x) have labels taken into S
by c^i. Route just their images using a common return word v as
above. Then u v c^i takes at least s+1 members of H into S with
length at most n-d+C(s+1)+k-1. This proves the claimed step since
d >= 1. The other images may end anywhere. In particular S need not
be a union of label classes, and the next pullback need not be one.

Start at a singleton in H and prepend these steps until the target
contains H. Prepend a return from Q to H at cost C(m). This proves
(1) even if some sizes were skipped. For the stated sufficient
condition use

    C(m) <= (n-2)(n-1)/2,
    (k-1)(n+k-2) <= kn       when n >= k^2+3k,
    sum C(s+1) <= n(k-1)(k+2)/2.

Their sum is at most 1+n(n+k^2+3k-5)/2 <= (n-1)^2.

The same proof works if the cycle powers are replaced by words of
length at most L preserving H with a positive probability distribution
sending each point of H uniformly over H. Replace n+k-2 by n-1+L.
The pointwise zero sum is then a weighted sum.

## Context and checks

For the averaging argument see [Steinberg](https://arxiv.org/abs/0910.0410).
Compare [Thompson's regular cluster theorem](https://github.com/empath-nirvana/cerny-regular-clusters/tree/4a50637ff8104272ece4eb07ddc585c41929c3ee):
there every word of a given length over the cluster alphabet must
enter the cluster. Here a label-preserving return can be chosen
after a prefix and only for selected outputs. We do not use that
theorem or claim disjoint classes or priority.

Run [the checker](check-selective-return.py) with Python 3.10+.
Take the cycle fixing outsiders, label all outsiders by zero, and
for each outsider include a separate letter moving just it one
step down a chain ending at zero. Enumerate every possible extra
letter. For (k,m)=(2,2),(3,1),(3,2),(4,1) respectively there are
224, 232, 2975, 2845 synchronizing choices. The checker uses inverse
subset BFS for exact resets and every eligible target, including
the test on projected masks. It checks the arithmetic at the size
threshold for k=2 through 999. These are finite tests, with no
proof-assistant formalization. The existence of the prescribed
return structure is an assumption. The general problem remains open.
