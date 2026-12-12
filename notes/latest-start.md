# The latest starting vertex of a chronological relation

Let Q have n >= 3 states. Assign to each unordered pair e a proper
subset D_e containing e. Suppose a total order satisfies

    e earlier than f implies e is not contained in D_f.

As usual one can put all default pairs (D_e=e) at the end. Take one
orientation per pair for the rational matrices

    R_xy = (e_x - e_y) 1_(Q minus D_xy)^t.

Here we keep **all** edges with nonzero coefficients, including
defaults. This differs from the exceptional support used in the
[component argument](component-pairs.md).

## A necessary condition in arbitrary size

In a nonzero relation write a_xy = -a_yx for the signed coefficients.
Let F consist of its nonzero edges, on their endpoints. Put
c_x = sum_y a_xy. At x the column equations give

    sum_(y with z in D_xy) a_xy = c_x    for every z.

By [triangular recursion](ordered-completion.md), c_x is nonzero on F.
In incident time order the numbers p_xy = a_xy/c_x have sum 1 and obey

    p_xy = 1 - sum_(xw earlier than xy with y in D_xw) p_xw.

Only F edges enter this sum. The first term is 1. Degree one would
force the sole incident set to contain every state by the column
equations. The second term is 1 since it cannot vanish. Thus minimum
degree is at least three.

Write s(x) for the time of the first incident F edge.

**Theorem.** In every component of F, each vertex maximizing s has
at least two negative normalized coefficients and degree at least
five. In particular the chronological matrices are independent for
n <= 5.

**Proof.** Suppose there is only one negative coefficient at x,
on xy. There must be at least one since the sum is 1. If k positive
terms occur before xy, they are all 1 by the recursion. The negative
term is at least 1-k. Equality is forced by the row sum, and no
positive terms can follow it. Thus xy is last at x and *every*
incident F set at x contains y.

Let yz start y. If z=x, then s(x)<s(y) because xy is last at x.
Otherwise the column equation at x for z requires some incident F
set D_xw containing z. It contains y too, so xw must precede yz.
Again s(x)<s(y). This excludes a single negative at a latest start.

With at most four terms the first two are 1 and the third, if
negative, is -1. Two negatives would then give sum strictly below 1.
This proves the degree claim. QED

The strict increase of s also excludes any chain of single-negative
vertices returning to its starting point. In testing a proposed
relation it suffices to compute the normalized coefficients from the
sets, without choosing their signs in advance.

## Reduction to small active sets

Let A be the endpoints of F. Intersect each live set with A. All
column equations on A persist. No such intersection can be A itself.
Indeed if D_xy contains A, xy must be first among live edges. At x
it contributes 1 to the recursion at the second neighbor, forcing
a zero second term. Thus the restricted sets are still proper.

Consequently the following finite search on m vertices applies to
relations with m active states in **any** ambient size. It allows
arbitrary exceptional sets, independently of whether a shortest
reset word realizes them.

* Use one real coefficient per pair in increasing label orientation,
  and a positive time exactly when its coefficient is nonzero.
  A dead pair has empty membership flags and is ignored.
* Require both endpoints, properness, and for distinct live pairs
  e,f impose time(e) < time(f) whenever D_e contains f. Any ties
  can be broken arbitrarily.
* Require degree at least three and the displayed column equations
  with nonzero c_x. The equation at z=x defines the row sum.
  Membership selects a coefficient or zero using an if-expression.
  There are no products of real unknowns.
* Scale a distinguished live edge 01 to coefficient 1. In the first
  encoding it is globally first and its additional set members are
  an initial segment of the remaining labels. In the second, vertex
  0 has latest start and its live neighbors are numbered consecutively
  in incident order starting with 1. Require at least five such
  neighbors and a live edge at every other vertex no later than 01.
  These normalizations are available by relabeling and scaling.

A rational relation would satisfy the real constraints, so an
unsatisfiable result suffices. The search does not bound coefficient
magnitudes or restrict them to signs.

## Computational result and rank consequence

Run [the check](check-latest-start.py) with Python 3 and the
`z3-solver` package, using `python notes/check-latest-start.py`.
Z3 5.5.0 returned `unsat` for the first-edge encoding at m=5,6
and the latest-start encoding at m=6,7. Times as well as coefficients
are exact real variables in quantifier-free linear arithmetic.
The m=5 instance checks a case also covered by the paper proof.
These conclusions rely on the solver and the encoding. No independent
proof certificate or proof-assistant formalization is supplied.

**Computer-assisted conclusion.** Every nonzero relation needs at
least eight active vertices. In fact each component of the nonzero
exceptional graph H has at least eight vertices. To see this, restrict
to one such component using [component cancellation](component-pairs.md).
Row sums are unchanged there. At least two live exceptional edges
remain at every vertex by the original minimum degree lemma. Hence
the same second-neighbor argument proves properness after restriction.
This gives a smaller instance of exactly the problem checked above.
In particular, components of the original exceptional graph of size
at most seven can be discarded during support pruning.

For arbitrary n let N=n(n-1)/2. Then

    rank >= N - floor(n/8).

Indeed compute the triangular multipliers w_xy for every ordered
pair, including defaults, so that a_xy = c_x w_xy. Join x,y whenever
both w_xy and w_yx are nonzero. In each resulting component the
skew equations determine all scalars from one of them. An edge
between components always has a zero multiplier at one end and thus
zero coefficient in every relation. Consequently any relation can
be split into relations on the separate components by keeping just
their internal edges. Each component contributing a dimension needs
at least eight vertices, proving the bound. Using only the paper
argument gives the weaker N - floor(n/6).

The application to shortest reset words uses one maximizing pair at
each tight internal cut and the full suffix fibre as in the
[chronological note](chronological-pairs.md). The finite check covers
all ordered set assignments through seven states, beyond assignments
arising in the earlier automaton samples. It leaves larger connected
supports and the joint assignment of non-tight cuts unresolved.
It does not prove the general Cerny conjecture.
