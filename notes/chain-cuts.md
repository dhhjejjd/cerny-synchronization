# Reusing state pairs along chains of prefix images

Consider internal cuts of a shortest reset word in a complete automaton
on n states. Let S_i be the prefix image and B_i the fibre of the suffix
containing S_i. An exterior fibre is any other fibre. For i < j we have
S_i not contained in B_j, by interval deletion. Most of the argument
needs only this property. We use the rational [cut spaces](shortest-cuts.md).
A simultaneous independent representative at every cut would give
L−1 ≤ (n−1)²−1. The [separated-pair result](separated-pairs.md) used
each unordered pair at most once. Here one pair can serve n−2 cuts.

## One chain

A chain is a list of cuts in time order whose images strictly decrease
by inclusion. Its root R is its smallest image. For the first cut
choose any exterior fibre. For each later cut choose an exterior fibre
meeting the preceding image in this chain. This is possible by deletion.
The chosen indicators are independent. At the last step, evaluation on
a point of that intersection sees the last indicator and none of the
earlier ones. Continue backwards. The indicators all vanish on R, so
independence persists modulo constants. Thus a single nonzero sum-zero
vector supported on R can serve as the output direction for the entire
chain. It can in particular be a difference of two states in R.

## A sufficient condition on the roots

Partition the selected cuts into k chains with roots R_j. Suppose k ≤ n
and every nonempty subfamily J with |J| < n satisfies

    |union_(j in J) R_j| ≥ |J|+1.                         (1)

Then the entire selection has simultaneous independent representatives.

For any at most n−1 roots, we can choose independent differences, one
per root. Indeed put a clique on each root. For any subfamily, group
its cliques by connected component of their union, omitting unused
vertices. Each component with v vertices contains at most v−1 cliques
by (1), counting multiplicities. Its edge differences span v−1
dimensions. The independent-transversal theorem of Rado, as in the
[forest test](forest-cuts.md), gives the claim. For k < n use these
independent directions with the chain construction.

For k=n choose rational directions u_j supported on their roots so
that every n−1 are independent. To see existence, use separate variable
coefficients in a basis of each root's sum-zero space. Each required
determinant is a nonzero polynomial by the preceding argument. Their
product is nonzero and takes a nonzero value over the infinite field
of rationals. These directions may be linear combinations of differences.

There is now a unique relation among directions up to scale, with all
coefficients nonzero. Rescale so their sum is zero. Group a proposed
matrix relation as sum_j u_j f_j = 0, with each f_j a combination of
the chosen functionals in its chain. Evaluating at each input shows
all f_j agree on the sum-zero space. Each f_j annihilates u_j, so the
common functional vanishes on a spanning set. Chain independence
finishes the proof. If individual pair representatives are desired,
expand a nonzero full minor multilinearly in the output differences.
Some choice of a pair per cut works, possibly differing within a chain.

**Cyclic intervals.** If every selected image is an interval in one
cyclic order, group by its first point. Images are distinct and
nonincreasing in size, so each group is a chain. The first two states
of each interval give the same pair throughout its chain. The resulting
distinct cycle edges form a forest on any proper subset of the cycle,
giving (1) and the required directions directly. This removes the
singleton exterior fibre assumption from the earlier interval
construction. The numerical length bound for intervals alone also
follows just by counting. The new conclusion concerns the matrices.

## Combining chains with a protected set of cuts

Suppose a disjoint collection already has independent representatives
with known output pairs, for example any selection of tight cuts by
the separated-pair theorem. Form the graph of these pairs, including
isolated states, and contract its connected components to r points.
Replace each remaining chain root by its image on these points.

If k ≤ r−1 and (1) holds for every nonempty subfamily of the projected
roots, the two collections admit independent representatives together.
Choose independent differences on the projected roots as above and
lift the endpoints to their respective roots. In a putative relation,
sum output coordinates within each component. This kills the protected
terms and leaves the independent projected directions. The chain
coefficients must vanish, then so must the protected coefficients.
The argument requires no separation between the two collections.
A connected protected graph leaves no room under this particular test.

## When the pair graph has more cycles

Assign one distinct unordered pair to each chain, inside its root,
and orient it. Let W_e be the span of the chosen exterior indicators
for edge e. One may also use other independent combinations of
exterior indicators within a chain. Full matrices have zero diagonal,
so restriction to sum-zero inputs is injective on their span by
the faithful lift in the forest note.

The exact rank loss equals the dimension of the space of assignments
f_e in W_e with signed sum zero at every vertex. Indeed these are
exactly the rows of a relation, and each f_e uniquely determines its
chain coefficients. This is a circulation with vector values.
If every edge lies on at most one simple cycle, the loss is

    sum over simple cycles C of dim intersection_(e in C) W_e.

Delete one edge per cycle to obtain a forest. Each deleted edge value
forces its circulation around its cycle, up to orientation. Subtract
these circulations in the ambient function space. Nothing can remain
on a forest by leaf removal. Since cycles are edge-disjoint, membership
in all edge spaces amounts precisely to the stated intersections.
In particular a cycle costs nothing if the union of its roots is Q,
since each function in the intersection vanishes on that union.

**Four-state example.** On 0,1,2,3 take transformations (0,0,1,3)
and (3,0,0,1). Subset BFS gives exactly two shortest words, 00110 and 10110.
Their nonempty prefix images and internal suffixes coincide. Both
have internal images

    {0,1,3}, {0,3}, {1,3}, {0,1}.

The three pairs force a triangle on just three vertices, violating (1)
for any chain partition. Put the first two cuts on edge 03 with
exterior indicators of {2} and {1,2}. Use {0} at edge 13 and {3}
at edge 01. The latter two spans already have zero intersection.
All four representatives are independent.

## Reproduction and limits

Run [the Python checker](check-chain-cuts.py) with
`python notes/check-chain-cuts.py` and the adjacent earlier helpers.
The first tests use root unions, then contract successively longer
tight tails using the first maximizing pair. Chain partitions are
searched exhaustively through n=4 and greedily thereafter. For n=4
a single-cycle test handles 720 further words, and explicit binary
circulation enumeration handles the remaining 192. For larger samples
the additional checks use bounded binary elimination and finally
seeded pair assignments with fibre exchanges. Binary independence
certifies rational independence via an odd minor.

| n | words | roots only | mixed | tight only after roots fail | further graph checks |
|---|---:|---:|---:|---:|---:|
| 2 | 6 | 6 | 0 | 0 | 0 |
| 3 | 354 | 354 | 0 | 0 | 0 |
| 4 | 36900 | 35436 | 96 | 456 | 912 |
| 6 | 2766 | 2360 | 23 | 0 | 383 |
| 7 | 3090 | 2605 | 27 | 0 | 458 |
| 8 | 3430 | 2828 | 35 | 0 | 567 |
| 9 | 3574 | 2932 | 44 | 0 | 598 |
| 10 | 3664 | 3072 | 21 | 0 | 571 |

The first three rows exhaust unordered pairs of distinct labelled
transformations and all shortest words. The others follow the
[earlier sampling protocol](tight-pairs.md) with seed 732 and at most
two shortest words on each of 3,000 inputs per size. The classical
chain construction was checked through n=16. The counts record the
first successful test, not necessity. The last search found certificates
on all 27 words left by the bounded search. A search miss would not
disprove existence.

These are paper proofs and finite computational checks, without
proof-assistant formalization. No priority claim is made. We do not
know whether every synchronizing automaton admits a shortest word
with such a chain assignment and zero circulation space. In particular
the union test alone is insufficient as a universal certificate.
The general square bound remains open here.
