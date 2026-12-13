# A binary obstruction to enlarged cut spaces

The [eleven-position result](eleven-slots.md) does not extend to all
positions. There is a strongly connected complete binary automaton
with a unique shortest reset on which **418 consecutive enlarged cut
spaces have total dimension at most 361**. The ratio of the number
of cuts to the dimension is unbounded in the family below.

Use the [cut conventions](shortest-cuts.md) on the rational sum-zero
space V. At boundary h after h letters, U_h is the image of the prefix
operator and B_h the row space of the remaining suffix operator.
The proposed spaces are

    C_h = U_h ⊗ (B_h + B_(h+1)).

Independent representatives would require the sum over every set of
indices to have dimension at least its cardinality. We violate this
necessary condition even for unrestricted tensor representatives.

## A bound inside a repeated letter

Suppose a letter b has image size N. Its operator M on V has rank
N−1 since its image is spanned by all differences of basis vectors
on the image of b. At any boundary with b immediately on both sides,
the prefix ends in b and the suffix begins with b. Thus

    U_h ⊆ im M,       B_h ⊆ row M.

For any two such boundaries h and j, even far apart, U_h ⊗ B_j lies
in the same space im M ⊗ row M of dimension (N−1)². In particular
a run of P copies of b gives P−2 consecutive enlarged spaces in
this common space. The issue is whether a shortest reset can contain
such a run with P much larger than N².

## Forcing the run

Choose s ≥ 2 lengths d_0 = 1 and d_i ≥ 2 for 1 ≤ i < s. Put

    N = sum d_i,    P = lcm(d_i),    H = P+1.

The NH states are triples (i,x,t) with cycle index i modulo s,
coordinate x modulo d_i and timer 0 ≤ t < H. Read left to right.

* At t = 0, b rotates x by one and leaves i and t unchanged.
  At t > 0, b sends the state to (i+1,0,0).
* At t < H−1, c increments only t. At t = H−1 it tests x.
  A hit x = d_i−1 goes to (0,0,H−1). Every miss goes to (1,0,H−1).

Both test outputs are fixed by c. From any state b reaches timer zero.
There cb advances one cycle and sets x to zero. By repeating cb at
least once, rotating by b and then increasing the timer by c, one
can reach any desired state. Also b has image exactly the N states
at timer zero.

**Claim.** The unique shortest reset is

    w = c b^P c^H,      |w| = 2H.

Indeed cb sends the full state set to exactly one zero coordinate
per cycle at timer zero. All images have this form because c makes
every timer positive, and the initial timer-zero states supply every
cycle. After P−1 more rotations every coordinate is a hit. The final
run tests them all.

For the lower bound track just the subset of all timer-zero states.
Their timers always agree. Before the first test, cycle indices
undergo only common cyclic shifts, so all cycles remain represented.
A test requires a run of at least H copies of c. In length at most
2H there can be only one such maximal run, since two need a separating b.
If the test splits the subset, its two outputs occupy distinct cycles.
Extra copies of c in this run fix them, and the remaining word cannot
test again. Hence they stay distinct.

Cycle zero guarantees a hit, ruling out a reset by uniform misses.
Without a preceding cb the subset still covers every coordinate at
the start of the long run, so there is also a miss. Otherwise take
the last cb before that run. It leaves one zero coordinate per cycle
and timer zero. Only b's can intervene before the maximal run starts.
If there are j such further letters, all coordinates hit exactly when

    j ≡ −1 (mod d_i) for every i,    equivalently P divides j+1.

Thus at least 2 + (P−1) + H = 2H letters are needed. Equality forces
the displayed word, including the initial cb.

## Consequences

For lengths (1,3,4,5,7) we have N = 20, P = 420, n = 8420 and
L = 842. The internal boundaries of the b run are 2 through P.
Taking h = 2 through P−1 keeps both h and h+1 internal. Hence

    dim sum C_h ≤ 19² = 361 < 418 = P−2.

Even allowing all cross terms U_j ⊗ B_k with both indices within
radius r of h fails on the P−1−2r centers from 2+r through P−r
whenever this count exceeds (N−1)². Take lengths (1,m,m+1,2m+1)
for m ≥ 2. The last three are pairwise coprime, so N = 4m+3 and
P = m(m+1)(2m+1). For every fixed 0 ≤ α < 1/2 and r = floor(αP),
the count divided by (N−1)² tends to infinity. This includes every
fixed radius for sufficiently large m by containment.

The [earlier window family](exponential-windows.md) allowed compensation
by independent output directions. Here both tensor factors are confined
by one letter. The example concerns the certificate only. Its length
is 2n/N, well below the Černý bound. A possible remaining approach is
to account for a long run using dimensions outside its internal cuts.
Whether such an accounting works in general is open here.

## Verification

Run [the standard-library checker](check-rotation-obstruction.py) with
Python 3.10 or later. It checks strong connectivity in both directions,
counts shortest words by breadth-first search on subsets, evaluates the
proposed word and checks the internal prefix images and suffix fibres.
The dimension bound follows from the factorization above. The finite
checks cover two instances and are not a formalization of the proof.
