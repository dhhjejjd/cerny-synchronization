# Splitting a set and merging across its boundary

Let Q be the state set of a complete deterministic automaton, |Q|=n.
Fix any nonempty proper H of size k, and write m=n-k. A cross pair
has one endpoint on either side of H. Let d be the largest over
cross pairs of their shortest lengths to merge **at a point of H**.
Assume d is finite. The word can move all other points arbitrarily.

Declare two states equivalent if every word (including the empty
word) takes them to the same side of H. This is a congruence.
Let F count unordered pairs of distinct equivalent states throughout
Q, and b be the largest class size inside H.

**Theorem.** Assume either b=1 or every equivalent pair can be
merged (the latter is automatic on synchronizing inputs). Then the
automaton synchronizes, with reset threshold at most the maximum
over 1 <= t <= b of

    (n-t)d + sum_{r=t+1}^k (n-r) + (t-1)(F+1) - binom(t+1,3).    (1)

In particular the Cerny bound holds if

    d <= m   and   (b=1 or F <= 2n-3).                           (2)

When b=1 this gives at most (n-1)^2 - binom(k,2) under d<=m.
For synchronizing inputs with all classes of size at most four,
d<=m suffices: F <= 3n/2 for n>=6, and for n=2,3,4,5 the maxima
with at least two classes are 0,1,3,6 respectively.

The test for a fixed H uses only the pair graph. Reverse searches
from the diagonals in H, from cross pairs, and from all diagonals
give d, the distinguishable pairs and the mergeable pairs. There is
no requirement of permutation letters, a transitive group, a prime
number of states, or a stationary measure.

## Proof

Start with Q and maintain a current image meeting H. Whenever it
straddles the boundary, take any cross pair and merge it in H at
cost at most d. This reduces rank and preserves the invariant.
If the image lies inside H and meets two equivalence classes,
first split it across the boundary. For an image of size r this
costs at most n-r. Indeed start with the two sides and refine at
round i by membership tests after words of length at most i.
Each round takes the common refinement with letter preimages of
the previous partition. A stationary round forces stabilization.
Just before a first split at length l there are at least l+1
classes, and at most n-r+1 since the r states still agree.
After splitting, merge a cross pair as above.

Stop this phase as soon as the image lies in a single class inside
H. Its size t is at most b. There were at most n-t cross merges,
and a split was charged at most once per size t+1 through k.
This is where requiring the merged point to land in H matters.

All later images stay within single classes, possibly outside H.
At size r>=2 choose a pair of minimum merging distance in the image.
Its shortest path stays within the F equivalent pairs up to the
final diagonal, never repeats a pair, and after the initial vertex
cannot visit any other pair of the current image: that pair would
have a shorter distance. Thus a rank drop costs at most

    F - binom(r,2) + 1.

Sum from r=2 to t to obtain (1). This uses the elementary shortest
pair argument related to the [slow-pair estimates](slow-cliques.md).

For (2) replace d by m. Before paying the terminal cost the amount
left below (n-1)^2 is

    binom(k,2) + (t-1)m + sum_{r=2}^t (n-r).

For t>=2 this is at least (t-1)(2n-t-1): the difference is
binom(k,2)-binom(t,2)-(k-t)(t-1) >= 0. The terminal cost divided
by t-1 is F+1-t(t+1)/6, at most 2n-t-1 since F<=2n-3 and
(t-2)(t-3)>=0. For t=1 there is no terminal cost.

## Consequence for the earlier prime-cycle result

In [flexible returns](flexible-core.md), an outsider can reach any
prescribed h in H in at most m steps by a simple path fixing H.
Thus d<=m. The equivalence on H is invariant under a prime cycle,
so its classes all have equal size dividing k. The splitting word
rules out one class. Hence b=1, proving the square for **all** m
in that theorem, without the previous lower bound on m or any
prior synchronization assumption. The same reasoning works whenever
the permutations preserving H act primitively there and H splits.

## Verification and obstruction

Run [the checker](check-split-return.py) with assertions under Python
3.10+. It enumerates unordered pairs of distinct transformations and
every nontrivial H. It checks splitting costs, terminal costs and (1)
against exact subset BFS wherever the hypotheses hold.

| n | admissible automaton and H choices | passing (2) | distinct automata passing (2) |
|---|---|---|---|
| 2 | 8 | 6 | 5 |
| 3 | 1314 | 555 | 246 |
| 4 | 304116 | 99156 | 23952 |

For the classical cycle x -> x+1 modulo n with a second letter
sending n-1 to 0 and fixing all others, the minimum of d-m over
all nontrivial H is 5,8,13,18,25 for n=5 through 9, respectively.
Thus a universal proof cannot simply posit an H satisfying (2).
These are finite computations, not an asymptotic lower bound.
The obstruction concerns this sufficient test, not the conjecture.
No proof-assistant verification or priority claim is made.
