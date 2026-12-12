# Combining several non-tight cuts

We give a joint rank bound using one set of states and many cuts.
We also test a different sufficient condition in a quotient by fixed
tight representatives. The two arguments are independent. In particular
the finite success counts for the quotient test are not claims about
the strength of the first bound.

Use the [cut spaces](shortest-cuts.md) of a shortest reset word of
length L on n states. S_i denotes the prefix image, T_i the remaining
suffix map, and B_i the fibre containing S_i. Write H for the tight
terminal segment, where a pair in S_i needs L−i letters to merge.
Choose one such pair per tight cut. Let J be any set of non-tight
internal cuts. Work over GF(2) with full zero-diagonal lifts as in
[the single-cut bound](row-reserve.md). The resulting dimension lower
bounds carry over to the rational generating matrices by integer minors.

## A common set of rows

Fix X of size at least two. Require T_h to be nonconstant on X for
each tight cut h whose chosen pair lies in X. For instance X can
contain the prefix image of any non-tight internal cut, by interval
deletion. For every i in J set

    w_i = max(0, |X intersect S_i| − 1).

For k from 1 to |X|−1 let r_k be the rank of the list of indicators
of all T_i fibres disjoint from X over indices i with w_i ≥ k.
Such fibres are exterior since S_i meets X. Put D_X(J) = sum_k r_k.

As in the [outside row calculation](row-reserve.md), take every
chosen tight pair xy touching the outside of X, use the matrix

    (e_x − e_y) 1_(Q minus B_h)^t,

and retain only its output rows outside X. Let l_X be the nullity
of that projected list. The local triangular recursion gives
l_X ≤ n−|X|. It uses only the separation of earlier chosen pairs
by later suffixes and so applies to this X.

**Theorem.** For every subset H' of H,

    dim sum_(i in J union H') A_i ≥ |H'| + max(0,D_X(J) − l_X).

**Proof.** Process the fibre indicators in decreasing weight order,
keeping each that extends the span. Against each kept indicator from
i use the full space of differences on X intersect S_i. These give
independent blocks of dimension w_i by independence of the indicators.
There are r_k kept indicators with weight at least k. Summing gives
D_X(J). Every resulting matrix has output supported on X and vanishes
on inputs supported on X.

For the inside tight pairs in H', restrict their suffix partitions
to X. They still have at least two blocks and separate every earlier
chosen inside pair. The [separated-pair theorem](separated-pairs.md)
gives representatives independent on sum-zero inputs supported on X.
Each chosen exterior block lifts to a suffix fibre, since the two
endpoints are in X. These matrices are independent modulo the preceding
blocks and still have output in X. Finally the remaining tight pairs
in H' contribute their count minus at most l_X by outside projection.
The tight cuts alone give the other term of the maximum.

**Consequence for a deficient collection.** If it has p non-tight
cuts J then p is positive and every admissible X must satisfy

    D_X(J) < p + l_X ≤ p + n−|X|.

There is a useful count without elimination. Suppose t of the selected
images S_i, i in J, contain X. For those cuts the indicators of
Q minus B_i vanish on X, have weight |X|−1 in the construction and
are sums of eligible fibre indicators. They are nonzero and distinct
by interval deletion. A binary space of dimension r has at most
2^r−1 nonzero elements. Therefore

    D_X(J) ≥ (|X|−1) ceil(log_2(t+1)).

If the t images are nested the logarithmic factor can be replaced by
t. Indeed each later complement meets the previous image, on which
all earlier complements vanish. The same proof works for the first
indicator by its nonemptiness. For just one cut and X=S_i the theorem
recovers the single-cut bound.

## Pair and triple pruning in a fixed quotient

Now fix independent binary representatives of H and let M be their
span. This is a separate certificate. Our implementation tries the
full exterior sum for each first maximizing pair and verifies rank
before use. The fixed choice is not assumed to work universally.
For a subcollection K of non-tight cuts define

    q(K) = dim(M + sum_(i in K) A_i) − dim M.

If q(K) ≥ |K| for every K, Rado's independent-transversal theorem
in the quotient provides independent choices together with the fixed
tight representatives. We use the generating differences and exterior
indicators, so lifting choices gives rank-one matrices. Failure for
a fixed M would not rule out other tight representatives.

For each possible positive size p of a deficient K perform the following.

1. Keep only indices with q({i}) < p. If fewer than p remain, this
   size is impossible. A survivor for p=1 is a singleton obstruction.
2. Join two survivors when their pair has q < p. Repeatedly discard
   vertices of current degree below p−1.
3. For p ≥ 3 discard an edge ij if fewer than p−2 common neighbors
   k satisfy q({i,j,k}) < p. Alternate with degree deletion to stability.

A deficient p-set must survive intact. Monotonicity makes it a clique
and all p−2 other members qualify for each edge. Thus emptying the
candidates at every p suffices. Survival alone proves nothing.
The pair test stops after step 2. When only p or p+1 vertices survive,
one can check all remaining p-sets by omitting zero or one vertex.

## A limitation on a genuine shortest word

In the classical 13-state word of length 144 there are 78 tight
and 65 non-tight cuts. With the first maximizing pairs and full
exterior sums as above the maximum q of a triple is 63. Thus at p=64
every vertex, edge and triple survives, even though each of the 65
sets of size 64 has q=65. The first size left undecided by the triple
test is 64. The complement check settles both remaining sizes.
Direct independent representatives also verify this word.
This example precludes using triple pruning alone with that fixed
choice as a universal proof.

## Reproduction

Run [the Python check](check-multi-reserve.py) with
`python notes/check-multi-reserve.py` from the repository root, without
-O. The previous [sampling protocol](tight-pairs.md) uses seed 732,
3,000 inputs per size and at most two shortest words per input.
For every word with at least two non-tight cuts, the program compares
the weighted bound to the direct binary rank of the full collection
for each X equal to a non-tight prefix image. There were 14,145 such
words. This check does not enumerate their subcollections.

The following columns count first successes, starting with the local
loss test from the previous note. Only its misses go to the fixed
quotient. Every one of those 2,121 words also received a separate
direct certificate by binary exchanges, with singleton choice lists
forcing the prescribed tight matrices. The exchange code checks the
resulting choices and their full rank.

| n | words | previous local | quotient singletons | pairs | triples |
|---|---:|---:|---:|---:|---:|
| 6 | 2766 | 2355 | 1 | 394 | 16 |
| 7 | 3090 | 2573 | 0 | 496 | 21 |
| 8 | 3430 | 2951 | 0 | 469 | 10 |
| 9 | 3574 | 3159 | 0 | 410 | 5 |
| 10 | 3664 | 3365 | 0 | 297 | 2 |
| Total | 16524 | 14403 | 1 | 2066 | 54 |

The classical check enumerates all 43,680 triples and all single
omissions from the non-tight list. These are finite computational
results. The general bounds and pruning implications are paper proofs,
without proof-assistant formalization. No priority claim is made.
A uniform argument that rules out every deficient collection for
some shortest word remains missing.
