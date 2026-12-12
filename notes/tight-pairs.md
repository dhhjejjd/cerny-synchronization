# Pair distances and the rank of a terminal segment

Take any shortest reset word of length L in a complete synchronizing
automaton on n ≥ 2 states. Write S_i for the prefix image at cut i,
T_i for the remaining suffix map and B_i for its fibre containing S_i.
Here B_i denotes an actual set of states. Use the rational sum-zero
space V and the spaces A_i from [the cut question](shortest-cuts.md).

Let d(x,y) be the shortest length merging x and y, with d(x,x)=0.
These are the usual distances to the diagonal in the pair automaton.
Put

    h_i = max { d(x,y) : x,y in S_i },    g_i = L−i−h_i.

The minimum length resetting S_i is L−i by concatenation. In particular
g_i ≥ 0. Applying the next letter costs one step, so h_i ≤ 1+h_(i+1).
Consequently g_i is nonincreasing. Call an internal cut tight if g_i=0.
These cuts form a terminal segment, including every internal cut with
two remaining states. A pair attaining equality remains tight along
the rest of the path until it merges at the end.

## Rank theorem

At each tight cut choose **any** ordered pair x_i,y_i in S_i with
d(x_i,y_i)=L−i. Define

    X_i = (e_(x_i) − e_(y_i)) ⊗ (1_(B_i) restricted to V) in A_i.

For any m of these cuts,

    dim sum A_i ≥ rank {X_i} ≥ m − min(floor(n/6), floor(m/9)).

More precisely, minimal dependent supports of these representatives
are vertex-disjoint as graphs of state pairs. Each has at least six
vertices and nine edges. In particular any eight representatives are
independent. The deficit estimate is additive in n even for a terminal
segment of quadratic length.

The same conclusion holds for a selection of internal cuts outside
this segment if, for every selected i except the last, h_i exceeds
L−j for the next selected j and we choose pairs attaining h_i.
The last cut can use any distinct pair in its image.

## Proof

For selected i < j the suffix T_j cannot merge the pair at i because
its length is too small. Thus B_j cannot contain both endpoints of
any earlier edge. This also makes the unordered edges distinct.
Only this separation property is used below.

Consider a dependence with rational coefficients. At vertex x take
the row indexed by x of the maps from V into the ambient coordinate
space. Orientations give signed incident coefficients a_t. Listing
incident edges in time order with opposite endpoints z_t and writing
F_t for their respective fibres, the row condition is

    sum_t a_t 1_(F_t) = c 1_Q.

Indeed the annihilator of V consists of constant functions. Each F_t
contains x and z_t and excludes all earlier z_s. Evaluating at z_t
therefore gives a triangular recursion

    a_t = c − sum_(s<t, z_t in F_s) a_s.

The local solution space has dimension at most one. If an edge has
nonzero coefficient, both its endpoint rows have nonzero constants.
In particular if some state lies outside every incident fibre at x
then all incident coefficients vanish. This holds whenever a pair
through x has distance greater than the largest remaining suffix
length among the incident cuts.

A minimal dependent support is connected, since distinct components
use disjoint rows. Two such supports meeting at a vertex have
proportional nonzero rows of signed coefficients there by the
recursion on their union. They therefore use the same incident edges.
Propagation along these edges forces the supports to coincide.
The dimension of the relation space is the number of minimal supports.
Indeed each gives one relation up to scale, the supports are disjoint,
and subtracting a multiple of a minimal relation inside any nonzero
support eliminates an edge without introducing any new ones.

Restrict now to a minimal support. Normalize each row separately to
c=1. The recursion makes its coefficients integers, all nonzero.
Evaluation at x gives sum a_t = 1. Degree one is impossible since
a single proper fibre cannot be constant. The first two coefficients
must be 1,1, excluding degree two. At degree three the list is
1,1,−1. At degree four the third coefficient can only be −1 or 1,
and −1 would force the fourth to vanish. Hence the list is 1,1,1,−2.
In both degrees the last neighbor belongs to **every** earlier
incident fibre by evaluation there.

If the support has at most five vertices, all degrees are three or
four. The endpoints x,y of its latest edge have a common neighbor z
by minimum degree. Of xz and yz, the later edge has a fibre containing
all three vertices by the last-neighbor property at its endpoint x
or y. This contradicts separation of the earlier edge. Hence there
are at least six vertices and by minimum degree at least nine edges.
Counting disjoint supports proves the theorem.

## Checking independence without matrix elimination

On the remaining edges at each vertex run the recursion with c=1.
If the resulting sum of indicators is not identically one, discard
the whole star. Otherwise discard just the edges with coefficient zero.
Repeat until stable. Each removal is forced in every dependence by
the local equation. An empty remainder certifies independence.
A nonempty remainder still needs consistency of signs and scales
across edges. In fact the remaining nullity is easy to compute.
Write b(x,e) for the normalized local value at an endpoint of e.
Along e=xy propagate c_y = −c_x b(x,e)/b(y,e) from a root with
value one. All denominators are nonzero at stability. A component
contributes exactly one dimension if every edge agrees with these
propagated values, zero otherwise. This follows because opposite
signed coefficients on each edge are precisely the remaining
conditions for the rows to define a single relation.

[Python check](check-tight-pairs.py) runs with
`python notes/check-tight-pairs.py` and imports the
[earlier helpers](check-shortest-cuts.py). It computes pair distances
by reverse BFS, chooses the lexicographically first maximizing pair,
checks the recursion and independently verifies full rank modulo
1,000,003. Full modular rank implies rational independence.

* All shortest words for unordered pairs of distinct transformations
  on 2, 3 and 4 labelled states gave 6, 354 and 36,900 words.
* For each n from 6 through 10 we generated 3,000 inputs with seed
  732 across the run, using a permutation and a perturbed permutation
  and taking up to two shortest words per input. There were 16,524
  words, including 829 with at least nine tight internal cuts.
* For the classical Černý words at n=3 through 15 the number of
  tight internal cuts was n(n−1)/2 in every run.

Every tested list was eliminated by the local rule and had full
modular rank. [Lean with Std 4.33.1](TightPairs.lean) verifies only
the degree-three and degree-four integer implications. The distance,
graph and dimension arguments are paper proofs.

## Scope

The classical pair automaton supplies the distance function. For
background see [Volkov's survey](https://arxiv.org/abs/2508.15655).
The dimension estimate concerns specific representatives and makes
no priority claim. It does not establish independence in all cases,
and even independence on the entire tight segment would leave the
earlier cuts and their interaction with this segment unresolved.
For example at n=15 the classical word has 195 internal cuts and
only 105 are tight. The general square bound remains open here.

