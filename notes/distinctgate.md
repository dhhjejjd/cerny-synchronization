# Two distinct exceptional outputs on a prime cycle

Let a complete automaton on n >= 2p states have a letter a cycling
a set Y of prime size p >= 5. Exactly two inputs of b go outside Y.
Both belong to Y and their images are distinct. Denote these images
by X={x_0,x_1}, put M=Y minus Yb and m=|M|>=2. For 0<=j<p write

    c(l,j) = x_l a^j b,   l=0,1.

Assume all these entries lie in Y. A column j is clean if neither
entry belongs to M.

**Theorem.** The automaton synchronizes within (2p-1)^2 letters
under either condition.

* Every column is clean.
* At least one column is clean, m>=3 and p>=17.

Other letters are arbitrary. When a has two cycles of length p
and no other states the entries automatically lie in Y.
This treats distinct outputs beyond the [common-image case](twogate.md).
No synchronization assumption is needed.

## The budget

We seek a word w starting with b, followed by at most three blocks
a^j b with 0<=j<p, taking Y into Y. It is necessarily singular there.
Indeed the final block has at most p-m outputs from Y inside Y
and at most two more from X. If m=2 both extra outputs already
belong to Y minus M by cleanliness.

Such a return resets Y together with a. The cyclic shifts of its
indegree deviation span the zero-sum space by irreducibility of
the prime cyclotomic polynomial. For every proper nonempty target,
the pairings with these shifts sum to zero and some pairing is
nonzero. Thus inverse expansion can prepend w followed by at most
p-1 rotations. Start from a singleton at a collision to omit the
first rotation, as in [Steinberg's prime cycle argument](https://arxiv.org/abs/1005.1835).
The resulting word W resets Y, starts with b and costs at most

    (p-1)|w| + (p-2)(p-1) <= (p-1)(4p-1).

For a clean i, Q b a^i b is contained in Yb. The first b of W
therefore completes entry. The word b a^i W resets Q at cost at most
p+(p-1)(4p-1)=(2p-1)^2.

## Holes and the two entries per rotation

Label Y by residues with a adding one, and the exceptional inputs
by 0,d respectively. Adjacency means difference d or -d. After
any b the image lies in Y union X. If two adjacent points of Y
are missing, rotate these holes to 0,d and apply b to finish.
Thus assume M has no adjacent points.

Call y in Y minus M unique if it has just one preimage in Y
under b. At most m-2 points there are nonunique, since p-2 inputs
cover p-m outputs. Write N for the neighbors of M. Then |N|>=m+1,
since the translates M+d and M-d are distinct by primality.
Hence at least three neighbors are unique.

Choose three such y and for each fix an adjacent h in M. In the
second case only, we require the three h to be distinct. We justify
that choice below. Say entry (l,j) blocks the chosen edge if c(l,j)
is y or h. Each entry blocks at most one chosen edge, by disjointness
in the second case and cleanliness in the first.

Start on Y. Let R be the union of holes in Y after b or after
b a^i b for some 0<=i<p. Put r=|R|. Let u count unique points
outside R other than the three selected y. Then

    r >= p-m+2-u-3 = p-m-1-u.

If z is a hole and t is the unique preimage in Y of a point,
choosing j=t-z modulo p makes that point missing after the block
a^j b unless an available outside point supplies it. In particular
each of the u points consumes at least m entries equal to that
point, one for each z in M with a distinct j. These um entries
are disjoint from the entries blocking selected edges.

Suppose no desired return exists. For each selected y and every
z in R, use j=t-z for its unique preimage t after reaching that
hole. At least one entry in column j must block the edge, since
otherwise both y and h are missing and one final block suffices.
This costs 3r entries across the three edges.

For z in M there is a second charge. One can first suppress either
outside point x_l by choosing i to rotate a hole of M onto its
exceptional input before the second b. For a given l there are
m such i. After this preparation every z in M is still missing
except possibly those filled by c(0,i),c(1,i). At most two z are
filled for every one of the m choices, and none under full cleanliness.
For each z admitting the preparation, the other outside point must
be present and its entry must block the edge at j=t-z. Preparing
separately for both l forces both entries to block, with at most four
exceptions per edge. The preparation, the block for j and final
alignment use at most three blocks after the initial b.

Thus with e=0 under full cleanliness and e=12 otherwise,

    2p >= um + 3r + 3m - e.

For m>=3 the right side is at least 3p-3+(m-3)u-e, strictly above
2p in the claimed range. For m=2 we have u>=p-r-3 and e=0.
Substitution gives at least 2p+r, again impossible. This proves
the existence of w.

## Choosing disjoint edges when m>=3

In the cycle of step 2d, let q be the number of intervals of M.
Then |N|=m+q by taking the union of M+d and M-d. The bipartite
incidence graph between M and N is a disjoint union of paths,
one per interval, beginning and ending in N. Indeed consecutive
points of an interval share their intervening neighbor and different
intervals share none. At least q+2 vertices of N are unique.

In a path with k points in M, any at most k chosen neighbors can
be matched to distinct points of M. Omit an unchosen neighbor and
match toward that gap on each side. Thus if k+1 are chosen only
one must be discarded. If all q paths had to discard one, every
neighbor would be chosen, and the matching would have size m>=3.
Otherwise at most q-1 discards leave at least three.

## Verification and limits

Run [check-distinctgate.py](check-distinctgate.py) with Python 3.10+
and assertions enabled. It checks 235960 minimal lists of neighbors
at p=7,11,13,17 and constructs reset words on 1260 seeded two-cycle
examples. In 475 examples only one column is clean. The code checks
the actual reset image and cost. These tests do not formally verify
the argument. The case without a clean column, general two-hole
refills when m=2, and the general conjecture remain open here.
