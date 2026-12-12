# A tree basis for cut matrices

Let Q have n states and let T be **any tree on Q with a vertex of
degree at least three**. Work in the n(n−2)-dimensional space of
matrices with zero diagonal and column sums zero, as in the
[faithful lift](forest-cuts.md). For distinct x,y let P(x,y) be
the vertices of the unique path in T, including its endpoints. Put

    R(x,y) = (e_x − e_y) 1_(Q minus P(x,y))^t,
    E(x,y,z) = (e_x − e_y) δ_z,     z outside {x,y}.

Take R once for each unordered pair, in either orientation. We give
an explicit completion by n(n−3)/2 matrices E. In integral lattice
coordinates its determinant has absolute value **two**. Hence this
is a basis over the rationals and every field of odd characteristic.
Over GF(2) there is exactly one independent relation. It uses precisely
the R indexed by pairs of odd-degree vertices of T.

This construction replaces the circular order of the
[arc basis](arc-basis.md) by paths on a branching tree. The tree
is auxiliary and need not be a subgraph of the transition graph.

## Start with a three-leaf star

Choose a centre o and three neighbors a,b,c. On this four-vertex star
take all six path matrices and add E(a,b,o), E(a,c,o). These two
extras form an integral basis of column o, which all six path matrices
avoid.

In the other three columns retain the entries indexed by distinct
leaves (i,j), eliminating the centre row by the column sum. An oriented
leaf-centre matrix gives the sum of the two coordinate units with
first index i. A leaf-leaf matrix gives the difference of the two
units with the same second index (the remaining leaf). Modulo the
three differences, the three sums become the three pair sums of
three independent coordinates. Their determinant is ±2. The differences
were primitive disjoint coordinate differences, so the full determinant
also has absolute value two.

## Adjoin one leaf

Grow the tree by adding a new vertex x adjacent to p in the current
tree U of m vertices. Choose any leaf b of U different from p. Keep
the earlier E matrices unchanged. Use all R for the enlarged tree,
including the updated old pairs. Append these m−1 extra matrices:

    E(p,y,x) for y in U minus {p,b},     E(x,b,p).

We check the determinant in three groups of coordinates. Take row x
on the old columns, the old zero-diagonal column-sum-zero lattice,
and column x on U with sum zero. These are integral coordinates:
subtract the row-x entries using E(x,y,z) with y an old vertex
different from z in each old column z. The old lattice and the new
column remain as a direct sum.

The old generators have zero row x. Each old path matrix acquires
the additional column x equal to its output difference. Each new
R(x,y) has row x on the old columns equal to the indicator g_y of
the complement in U of the path from p to y. All g_y vanish at p.
For y other than p, subtracting the indicator for its parent from
g_y gives −δ_y. Hence they span the integral lattice off p. The
extra E(x,b,p) supplies δ_p.

Root U at p and set w_y=1 minus the number of children of y.
The weights sum to one, and sum to one on each rooted subtree.
Thus sum_y w_y g_y=0, since a vertex z is on the path from p to y
exactly when y lies in the subtree of z. The unique relation is
primitive since w_b=1. More explicitly one may replace the new
generator R(x,b) by sum_y w_y R(x,y) by a unimodular operation.
The remaining g_y still span off p and are a lattice basis there.

This weighted generator has zero row x. On the old columns it equals

    sum_(y ≠ p) w_y R_U(p,y),

because the terms with output e_p cancel by sum_y w_y g_y=0.
Subtract the same combination of updated old generators. Only column
x remains, with vector

    −sum_(y ≠ p) w_y (e_p − e_y).

Its coefficient at b is one. Together with the m−2 new column-x
differences it is an integral basis of that column. The determinant
therefore changes only by sign. The growth adds m path matrices and
m−1 extras, exactly the increase in dimension. This proves the claim
for every allowed starting star, growth order and choice of b.

## Binary exception

Write O for the vertices of odd degree. The sum modulo two of the
path matrices indexed by pairs in O is zero. For a fixed row u in O
and column z different from u, the contributing other endpoints are
the odd vertices different from u in its component of T minus z.
This component has exactly one edge to z, so it contains an odd
number of odd-degree vertices by the degree sum in the original tree.
Excluding u gives an even count. The diagonal and rows outside O
already vanish. There are at least two leaves, so this relation is
nonempty. A determinant of absolute value two gives binary nullity
one: nullity at least two would allow integral row operations producing
two even rows and a determinant divisible by four. Thus the indicated
relation is unique over GF(2).

## Applying the basis to a reset word

Let S_i be the prefix image at an internal cut and T_i the remaining
suffix map. A listed matrix (e_x−e_y) 1_F^t is available if x,y lie
in S_i and F is a union of fibres of T_i. Indeed F avoids x,y and
hence avoids S_i. Match cuts injectively to available basis elements.
Such a matching certifies rational independence of all chosen
representatives, and hence the square bound if it covers a shortest
word. These are sufficient conditions. They do not require every
prefix image to be a path.

**A five-state example.** Use letters with image lists (2,0,1,3,2)
and (0,4,3,2,1). Subset BFS with ties gives the unique shortest word
010010010. Start with centre 1 and neighbors 0,2,3. Attach 4 to 0
with b=2. The following table specifies the eight representatives.

| cut | prefix image | output pair | indicator support |
|---|---|---|---|
| 1 | 0123 | 01 | 4 |
| 2 | 0234 | 02 | 1 |
| 3 | 123 | 23 | 04 |
| 4 | 013 | 03 | 24 |
| 5 | 024 | 24 | 3 |
| 6 | 12 | 12 | 034 |
| 7 | 01 | 01 | 234 |
| 8 | 04 | 04 | 123 |

The last three images force the consecutive sequence 2,1,0,4 up to
reversal in any cyclic interval representation. The remaining vertex
3 would lie between 4 and 2, making 013 disconnected. Thus the
cyclic **prefix interval** condition fails. This does not exclude
every other use of a cyclic basis.

**An infinite branching example.** Let m=n−1 ≥ 3. Fix state 0 under
all letters. On 1 through m let A send all to 1, let a cycle them in
order, and let b send m to 0 fixing the others. The word A a^(m−1) b
resets in m+1 steps. Without A at least m occurrences of b are needed,
and b alone does not reset. If a shortest word uses A, its last A
leaves the pair 0,1 since no proper prefix resets. At least m−1
rotations and a deletion are still needed. Thus the word is shortest.
Its internal images are the pairs 0,i, and the suffix fibre containing
0 is exactly that pair. A star centred at 0 supplies every R(0,i).
No cyclic order makes all m pairs adjacent.

## Checks and scope

Run [the checker](check-tree-basis.py) with
`python notes/check-tree-basis.py` beside the earlier helpers.
Prüfer codes enumerate every labelled branching tree on 4 through 7
vertices, respectively 4, 65, 936 and 14,287 trees. For one deterministic
completion per tree the code checks the binary rank of the whole list
and the path sublist, and the exact odd-pair relation. It checks exact
integer determinants through six vertices, omitting one off-diagonal
entry in each column. It verifies the five-state certificate, uniqueness
and all cyclic orders, and tests the star words through n=30 with
shortest-length BFS through n=11.

These are paper arguments with finite computational checks and no
proof-assistant formalization. No priority claim is made. The general
question of independent cut representatives is unresolved here. This
basis test alone is not universal. On the four-state classical word
all eight elements would be needed. Every branching tree there is
a star. Its three centre-leaf path matrices require the corresponding
two-state images, but the classical two-state images form a cycle,
with only two neighbors at the centre. No improved general reset
bound is claimed.
