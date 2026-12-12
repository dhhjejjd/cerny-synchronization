# Endpoint replacements and the fixed tight quotient

In the classical Černý family the fixed tight representatives used in
[the quotient experiments](multi-reserve.md) extend to an explicit
basis for every n ≥ 3. This verifies q(J) ≥ |J| for **every** set of
non-tight cuts with those representatives held fixed. We also show
that tests limited to small subcollections lose information even on
this family. The result concerns a particular basis for the classical
words, whose threshold is already known.

## A cyclic basis change

Index n states cyclically. Write [s,s+d] for the forward arc of d steps,
1 ≤ d ≤ n−2. Use the full zero-diagonal, column-sum-zero model of the
[cut spaces](forest-cuts.md) over any field. Write v_s for a coordinate
vector and δ_b for a coordinate functional. Define

    E(s,d) = (v_s − v_(s+1)) δ_(s+d+1),
    R(s,d) = (v_s − v_(s+d)) 1_(Q minus [s,s+d]).

All E form an integral basis. In column b their differences are the
edges of the path on Q minus b and span its sum-zero lattice. There are
n(n−2) coordinates. An R expands as a rectangle of E coordinates with
coefficient one, with edge starts on [s,s+d) and columns outside the
closed arc.

**Replacement theorem.** Choose a family F of arcs of length in steps
at most floor(n/2). At each start its selected lengths must form an
initial segment, possibly empty. Replace E by R exactly on F.
For odd n the result is always a basis. For n=2h let D be the set of
endpoints of selected length-h arcs. The nullity is the number of
whole orbits of t ↦ t+h+1 modulo n contained in D. In particular if
none is contained, the change of basis has determinant one.

**Proof.** Use the E coordinates. The unreplaced unit vectors allow
us to retain only rows and columns indexed by F. With rows indexed
by replacement vectors, denote the coefficient in column E(a,r) by
C(a,r) and put C(a,0)=0. Change coordinates simultaneously to

    C(a,r) − C(a,r−1).

This has determinant one by the initial-segment assumption. For
t=a+r, the new entry in row R(s,d) equals

    [s+d=t and d≥r] − [s=t+1 and d≥n−r].                 (1)

Indeed the edge at a must be on the output path. Along the input
columns t,t+1 the complement indicator changes only on leaving the
arc at its end or entering it at its start. At r=1 the omitted
column a+1 has coefficient zero for every rectangle using edge a.

The positive term groups arcs by end, with triangular blocks of
diagonal ones in increasing length order. The negative term is
possible only for even n and d=r=h. In that case row endpoint s+h
equals t+h+1. Ordering all shorter arcs first leaves a block triangular
matrix. Its last block is identity minus the shift permutation restricted
to D. Each path component gives determinant one, and each whole cycle
gives nullity one in every characteristic. This proves the theorem.

The basis change itself requires no automaton. For use on a general
word it suffices to assign distinct basis elements to cuts with
membership in their spaces. For example R is allowed when its endpoints
belong to the prefix image and its closed arc is a union of suffix
fibres. For E it suffices that its output pair be in the image and its
column a singleton exterior fibre. Neither requirement forces equality
of the image with the arc.

## The classical fixed choices

Let a add one modulo n, and let b send n−1 to 0 and fix the other
states. Take the classical shortest word b(a^(n−1)b)^(n−2) of length
L=(n−1)². The [interval calculation](shortest-cuts.md) gives image
[s,s+d] at cut i=1+n(n−2−d)+s, with 0 ≤ s < n. Exterior points
are singleton fibres. The remaining length is nd−s.

For a pair s,t=(s+d) mod n, now allowing d up to n−1, its shortest
merging length is

    min(nd−s, n(n−d)−t).                                 (2)

Each directed cost is achievable by rotating the first endpoint to
n−1, applying b and repeating until the forward distance is zero.
For the lower bound put potential zero on merged pairs. Under a each
directed cost decreases by at most one, including wraparound. Under b
only a pair containing n−1 moves. With that endpoint first the cost
drops by one, and the opposite cost increases unless the pair merges,
when the previous minimum was one. Thus the minimum can drop by at
most one per step.

Every other pair of an arc of d steps is at forward distance at most
d−1 in the arc order, so it merges in at most n(d−1) < nd−s steps.
By (2) the cut is tight exactly when 2d<n, or 2d=n and s≥d. Its
unique tight pair is the pair of endpoints. Thus the fixed tight
matrices, up to signs, are precisely R on this initial-segment family.
In the even case D={0,...,h−1}. Of these points only h−1 maps back
into D, and its image 0 then leaves D. There is no whole orbit.

Consequently keeping all these R and taking E at every other cut gives
a basis over any field. If M is the fixed tight span and A_i the full
cut spaces, this proves

    q(J) = dim(M + sum_(i in J) A_i) − dim M ≥ |J|

for every subcollection J of the non-tight cuts. The full non-tight
list has p=n(n−3)/2 elements and q=p, since there are n(n−1)/2 tight
cuts. The case n=2 has no internal cuts.

## A lower bound on the size of a local rank witness

For n ≥ 6 consider four consecutive states, relabelled 0,1,2,3 by
rotation. Write an E coordinate as (edge start, column). Define a
linear functional λ on the matrix space by the following weights
and zero elsewhere.

| edge start | column of weight +1 | column of weight −1 |
|---|---:|---:|
| 0 | 2 | 3 |
| 1 | 3 | 0 |
| 2 | 0 | 1 |

This nonzero functional kills all tight R. To see this directly,
write H(s,d)=R(s,d)−R(s+1,d−1), with R(s,0)=0. From the rectangles,

    H(s,1) = R(s,1),
    H(s,d) − H(s,d−1) = −E(s,d−1) − E(s+d−1,n−d)   (d≥2).

The row sums of the weights vanish, so λ kills H(s,1). The two
coordinates on the right have (start,column) equal to (s,s+d)
and (s+d−1,s). For 2≤d≤floor(n/2) the only pairs meeting the table
are (0,2) with (1,0), (1,3) with (2,1), and (0,3) with (2,0).
Their weights cancel. Induction gives the assertion.

If a cut image contains all four states or none, λ kills its **entire**
cut space. The generators use adjacent differences within the image
and columns outside it. In the first case the columns avoid the table,
and in the second the edge starts avoid it.

For any k ≥ 1 chosen non-tight cuts their membership patterns divide
the cycle into at most 2k constant runs, by counting arc boundaries.
Each disjoint group of four consecutive states within a run supplies
an independent annihilator by disjoint coordinate supports. For run
lengths l_j this gives the upper bound

    q(J) ≤ p − sum_j floor(l_j/4)
         ≤ p − max(0, ceil((n−6k)/4)),      |J|=k.

Indeed at most three states are left over in each run. In particular
when n>6k **every** subcollection of size at most k has q strictly
below p, despite q=p for the full list. A pruning rule that needs some
subcollection of at most k cuts to reach the full threshold p cannot
settle that threshold. This is a limitation of that specific rule
with M fixed. It does not preclude combining many smaller bounds,
testing complements, or using the basis above.

## A quadratic shortfall for fixed k

The same calculation works on a constant interval of length l with
4 ≤ l ≤ floor(n/2)+1. Number its states 0 through l−1 locally.
Take a skew-symmetric array with zero diagonal and zero row sums on
0 through l−2. For each i<j put its entry w_ij at (i,j+1) and its
negative at (j,i). This placement is injective, uses only the
interval, and preserves row sums. In the formula for the H difference,
the two positions occur together for s=i and d=j+1−i. Their only other
possible occurrence would require d=n−(j−i)>floor(n/2). Thus each
array defines an annihilator of M and of all the chosen cut spaces.
This works also in characteristic two with the zero diagonal imposed.

The array space has dimension (l−2)(l−3)/2. Entries above the diagonal
away from the last index can be chosen freely, then zero row sums
force the remaining entries and the last equation follows by skew
symmetry. This recovers the table for l=4.

Split any run longer than floor(n/2)+1 in two pieces of at most that
length. At most one run needs this, so there are m ≤ 2k+1 pieces.
Their annihilators have disjoint supports. With u_j=max(0,l_j−3)
for the new lengths, their dimensions are at least u_j²/2 each.
Cauchy–Schwarz now gives

    p − q(J) ≥ max(0,n−3(2k+1))² / (2(2k+1)).

Thus for fixed k even the best single k-cut subcollection misses
quadratically many dimensions of the full quotient as n grows.

## Verification and scope

Run [the checker](check-arc-basis.py) with
`python notes/check-arc-basis.py` beside the earlier helpers.
It exhausts the allowed initial segments at n=3 through 7, respectively
8, 81, 243, 4,096 and 16,384 families. The numbers singular were
0, 1, 0, 127 and 0. It checks (1), exact integer determinants and
binary nullity. For the classical words through n=40 it checks (2)
by reverse pair BFS, identifies the exact fixed list from the previous
code, and verifies full binary rank. It also checks the local functional
through n=40 for n≥6, with integer weights.

The general statements are paper proofs with executable finite checks,
without proof-assistant formalization. No priority claim is made.
For arbitrary automata we do not know that an appropriate cyclic basis
can be assigned, or that some fixed tight list admits an independent
extension. The general square bound remains open here.
