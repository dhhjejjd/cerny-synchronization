# Charging rounds to original edges

Consider the [edge history policy](edge-history.md). After a prefix
p take a tree T spanning the image (extra vertices allowed), r=|T|
edges. Order the state pairs. A move takes the first present pair
and applies one of its prescribed merging words to all edges, dropping
loops and duplicates. A menu may be a single shortest pair word.
The current graph stays connected when starting from T, so reaching
the empty edge set resets the image. Every move deletes at least
one edge.

Here we retain the identities of the **initial** edges that can pay
for different rounds. This gives a polynomial-size weighted graph
from the transition table and explicit menus. Its independent sets
bound the cost. We also show that exact worst-cost evaluation for
all subsets of T is NP-complete in decision form, even with unit
cost on a star. All complexity statements concern the specified
policy, not the shortest reset problem.

## One or two original edges

An event (e,i,c) means original edge e pays c letters in round i,
where 1 <= i <= r. Construct possible events by simulating just e
and possible event pairs by simulating two distinct original edges.
Each tracked edge starts live at its original pair. A paid edge
retains its event record and is no longer live.

For up to r rounds while any tracked edge is live, allow any pivot
no later in the priority order than the first live pair. Use any
word w in the pivot's menu. If the pivot is a live pair, record
the current round and |w| for its owner. Reject a tie of two live
owners at the pivot. Apply w to the remaining live pairs and reject
if any collapses. Keep an output only when all tracked edges are
paid. Untracked pivots need not have real witnesses: this relaxation
can overestimate the cost.

Use all one-edge outputs as vertices, with weight c. Join vertices
if they have the same owner, have the same round, or are absent
together from the corresponding two-edge outputs. This is the
conflict graph G. Each simulation has at most two slots, each storing
a state pair or a round and a menu length. Merging identical records
after each round gives polynomial construction time in the number
of states and total explicit menu data.

**Bound.** Writing alpha_w for maximum independent-set weight,

    reset threshold <= |p| + alpha_w(G).

In fact the second term bounds the maximum policy cost from every
subset of T and every menu choice. To prove this, assign each round
to one original edge mapping to that round's pivot. Such an owner
exists by construction of image sets, and cannot be used again
because it collapses. Track any two chosen owners until their payment.
The actual pivot is always at or before the first live tracked edge.
Neither owner can collapse before its payment, and two owners paid
at different rounds cannot coincide while both live. Thus the real
trace passes all tests. Its events are independent and their weights
sum to the cost.

For a directly verifiable upper bound, assign nonnegative amounts
to cliques so that each event receives at least its weight in total
from cliques containing it. The sum of assigned amounts bounds
alpha_w since an independent set meets each clique at most once.
In particular amounts totalling at most (n-1)^2-|p| certify the
square. We have no universal construction of such a cover.

On the [six-state obstruction](tight-prices.md), take the prefix,
tree and priority from [the history test](edge-history.md), using
lexicographically first shortest pair words with a before b. The
exact maximum independent-set weight is 24, giving 25 with the
prefix. This computation uses no clauses specifying allowed edge sets.

## Exactness on a family encoding arbitrary graphs

Given a simple graph D, use a state for each vertex and one centre
0. The initial tree consists of all spokes from 0, with empty
prefix. The letter for vertex v sends v and all its neighbours to
0 and fixes the other states. Use this single letter as the menu
for the spoke of v. Order the spokes arbitrarily before other pairs,
which never occur. If total menus are desired, the two endpoint
letters always merge a nonspoke, and a shortest word can be used.
One may add an unused full cycle to make the automaton strongly
connected, leaving the prescribed spoke menus shortest.

Every run selects independent vertices: selecting v eliminates
all neighbours. Every independent set can itself be the initial
subset of spokes and then takes exactly its cardinality in moves.
Consequently the worst cost over subsets is alpha(D). The bound
above is exact too: events on adjacent spokes conflict because
both spokes stay in place until deleted and the first payment
would delete the other. Events with the same owner also conflict.
Every independent event set therefore projects injectively to an
independent set of D.

It follows by [Independent Set](https://www.cs.cmu.edu/~15451-s20/lectures/lec16-np-beamer.pdf)
that deciding whether the worst policy cost over subsets reaches a
given threshold is NP-hard. It is in NP by guessing a subset and
at most r menu choices. Computing the exact event packing is also
NP-hard even though building its graph is polynomial. This reduction
does not assert hardness for one fixed initial subset with singleton
menus, where direct simulation suffices.

## An unbounded advantage over fixed-width histories

Fix h >= 1 and take D to be h+1 disjoint cliques of t vertices each.
Order the spokes in t consecutive blocks, one representative of
each clique in every block. The exact worst cost is h+1. All events
from a common clique form a conflict clique, so h+1 unit amounts
certify this without an independent-set solver. Only h+1 distinct
spoke letters are needed.

In contrast, the earlier width-h [history bound](edge-history.md)
is at least t. After i updates, 0 <= i < t, every nonempty selection
of at most h spokes from blocks strictly after i, using distinct
cliques, has entry i. This holds initially. For the next update
take a desired selection from blocks after i+1. Choose a pivot
in block i+1 from a clique missing in the selection. All tests on
at most h members of their union pass at value i, and the pivot
fixes every selected spoke. All finite entries at a given depth
equal that depth by unit costs. This proves the induction, and
a final pivot at depth t-1 charges t. The ratio is unbounded for
fixed h. The construction compares two estimators for one policy,
not the reset thresholds of the underlying automata.

## Reproduction and limits

Run [the checker](check-origin-pairs.py) with Python 3.10+ and
assertions enabled. It checks all 1099 labelled graphs of sizes
one through five, the six-state cost and three history comparisons.
For unordered distinct synchronizing letter pairs it also compares
the packing with independent exact recursion on all subsets of the
star centred at state zero. Pairs are ordered by increasing merging
distance then lexicographically, and the first shortest word is used.

| states | automata tested | exact packing bound |
|---|---|---|
| 2 | 5 | 5 |
| 3 | 270 | 270 |
| 4 | 25728 | 23609 |

These counts measure agreement with worst subset cost, not agreement
with the shortest reset length. The tests are not a proof-assistant
formalization. Pairwise compatibility need not give one common run.
Choosing the tree and policy and controlling the total clique cost
in general remain open here. No priority claim is intended.
