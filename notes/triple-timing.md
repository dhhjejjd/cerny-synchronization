# Shortest-word timing for three-cut row obstructions

The [opposite-order test](opposite-orders.md) can fail in both
directions when only a tracked pair is retained at each tight cut,
even on a [shortest word](triangle-anchors.md). Here we keep the full
prefix images and allow a change of shortest word. The argument uses
replacement of intervals by other words, including a replacement of
equal length.

## Statement

Let w be a shortest reset word of length L for a complete synchronizing
automaton. At internal cut i write S_i for the prefix image, T_i for
the remaining suffix map, and E_i for the complement of the T_i fibre
containing S_i. Let B_i be the indicators of the individual fibres
in E_i. These sets of indicators are nonempty. Use binary ranks.

Fix a state order p. Each cut offers the rows

    e_x f^t,    x in S_i except its first member in p,    f in B_i.

Write R_p(I) for the dimension spanned by the offers of cuts in I.
The [row lift](opposite-orders.md) makes R_p(I) a lower bound on
the dimension of the original cut spaces together. The inequalities
R_p(I) >= |I| for **all** subsets would suffice for the square bound.

Let k be the first internal cut with |S_k|=2, putting k=L if absent.
Among shortest words maximize k. This depends only on the automaton,
independently of the order.

**Theorem.** For this choice of shortest word, for every order p at
least one of p and its reverse satisfies

    R_p(I) >= |I|     for every I with |I| <= 3

with the same direction for all these subsets. For any shortest word,
every deficient triple contains cut k. If k=L there are no such triples.

This concerns a necessary family of small-subset tests. Different
triples need not use compatible choices of representatives.

## What a deficient triple looks like

For i<j we have S_i meeting E_j by interval deletion. In fact T_j
is nonconstant on S_i. In particular the E_i are distinct, since
S_i misses E_i. The row space at one cut has dimension
(|S_i|-1)|B_i|. Two different cuts always have joint rank at least
two, as a common one-dimensional list would force equal E sets.

Suppose i<h<j have joint rank at most two. No image can have size
greater than two. Indeed size at least four already contributes three
dimensions. Size three would require a single exterior indicator
on two different rows. This fills the available dimension, forcing
all other offers to use that same indicator, impossible by distinctness.
Thus each cut uses a single row. All three rows must coincide since
two cuts using the same row already contribute at least two dimensions,
and three different rows give at least three.

Write the images as xy, xz, xu, with x the common later endpoint.
Here and below two letters denote an unordered pair. The neighbors
are distinct by deletion. Suffix ranks are nondecreasing. We must have

    |B_i|=|B_h|=1,     |B_j| in {1,2}.

Indeed two lists each with at least two indicators would span the
same two-dimensional function space, giving equal unions of supports.
Put A=E_i and B=E_h. The functions at j belong to the binary span
of the two distinct indicators of A and B.

* If T_j has rank two, E_j is the symmetric difference of A and B.
* If T_j has rank three, its two exterior blocks are precisely A
  and B, disjoint. In the binary plane the two disjoint block
  indicators and their sum are the only nonzero vectors. The sum
  has support E_j, different from both A and B.

In either case y lies in B and z lies in A. For y this follows from
separation of xy at h. For z use separation of xz at j and z outside B.

## Timing of the rank-three case

Let b be the last cut with suffix rank two. Thus h <= b < j. Write
v for the letters after b through j, so applying v and then T_j
gives T_b. The image v(Q) contains S_j, and meets exactly two of
the three T_j blocks. It therefore misses A or B.

If it misses A, following v by T_i resets Q, so j-b >= i by
shortestness. If it misses B the same reasoning gives j-b >= h.
In particular

    j >= b+i.

If j=b+i, the missed block must be A. The word v followed by the
suffix after i is another shortest word. After i letters its image
has size at least three, since v(Q) contains both points of S_j and
a point in another T_j block. When i=k this strictly increases k.
Thus equality is impossible on a word maximizing k once i=k is known.

## Why i must equal k

Suppose k<i. The earlier pair S_k is separated at all three cuts.
For suffix rank two at j this is impossible since three binary
indicators separating the same pair cannot sum to zero.

For rank three, S_k has one point in A and the other in B, since
each of T_i and T_h separates it. Under T_j the three earlier pairs
S_k, xy and xz therefore form the three sides of a triangle on the
three block images. The prefix of length k has rank two, so applying
it after T_j collapses at least one of these sides. For the corresponding
earlier cut q in {k,i,h}, its prefix followed by T_j and then this
rank-two prefix resets Q. Hence j-q <= k. But j-h >= i > k by the
timing inequality. This contradiction proves i=k.

## Why one direction works

Suppose opposite directions both have a deficient triple. Both use
S_k=xy and their centers must be opposite endpoints. Their middle
indices are different, since the only pair containing both endpoints
has already occurred. Name the triples (k,h,j) centered at x and
(k,h',j') centered at y with h<h'. Write S_h=xz, S_(h')=yt,
A=E_k and C=E_(h').

We have z in A and x in C. Since T_(h') separates xz, z is outside
C. If T_(j') has rank two, its exterior is the symmetric difference
of A and C. Both x and z lie in that exterior, contradicting separation
of xz at j'. Thus T_(j') has rank three, with exterior blocks A,C.

The pairs xy, xz and yt map under T_(j') to a triangle, since y is
in the central block, x in C, and z,t in A. As before applying the
rank-two prefix gives j'-h' <= k. Together with j' >= b+k and b >= h'
this forces equality j'=b+k. The equal-length replacement above
strictly increases k, a contradiction.

One can also start from any shortest word and apply the replacement
whenever two opposite deficient triples occur. The integer k strictly
increases and is bounded by L. No enumeration of shortest words is
needed to remove these obstructions.

## Equality and verification

On four states use letters in image-list notation

    a=(0,1,1,0), b=(0,2,1,0), c=(0,1,3,0), d=(0,1,2,0).

The word abcd is shortest. Its three images are 01,02,03. The exterior
lists are respectively the singleton at 2, the singleton at 1, then
both singletons. With 0 last this is a deficient triple. Here k=1,
b (the last rank-two suffix index) equals 2, and j=3. The replacement
gives cbcd, still shortest, with first image {0,1,3} and k=2.

Run [the check](check-triple-timing.py) with
`python notes/check-triple-timing.py` from the repository root.
It checks the example by subset BFS and examines every triple of
prefix pairs with a common center in the [earlier protocol](row-slots.md).
Such a center can always be placed last. The final two columns count
words admitting a deficient triple for some order, by final suffix rank.

| n | words | at least three pair cuts | rank two | rank three |
|---|---:|---:|---:|---:|
| 3 | 354 | 12 | 0 | 0 |
| 4 | 36900 | 3360 | 96 | 0 |
| 5 | 2393 | 1159 | 1 | 0 |
| 6 | 2766 | 1438 | 0 | 0 |
| 7 | 3090 | 1694 | 0 | 0 |
| 8 | 3430 | 1953 | 0 | 0 |
| 9 | 3574 | 2085 | 0 | 0 |
| 10 | 3664 | 2146 | 0 | 0 |

Only n=3,4 exhaust the indicated two-letter inputs. These checks
accompany a paper proof without proof-assistant formalization.
The use of full images is essential to the timing step that appends
a rank-two prefix. A tracked pair need not be the entire image.
Subsets of four or more cuts remain outside the theorem. The general
Cerny bound remains unresolved.
