# A common dimension budget for inverse steps of either sign

Let Q have n>=3 states and all letters be total functions.
The [binary expansion test](binary-cone.md) works at one size
and allows an inverse step losing states to remain unresolved.
Here we use the new size immediately, even if it is smaller.
The target is a set containing the image of a word on all of Q.

## A sufficient test

Track the sets S with 2<=|S|<n. Fix, over any field, a vector
v(S) in a space of dimension R. For example, take a direct sum
of spaces of dimensions r_k for sizes k=2,...,n-1, placing each
vector in its own size summand. No linear action on these vectors
by the letters is required.

Initially certify Q alone. In each simultaneous round:

1. Among uncertified tracked sets call S ready if some letter f
   has its inverse image of S already certified at the start of
   the round. Inverse images of size zero or one are ignored.
2. Form the span of the vectors of all uncertified tracked sets
   which are not ready. Certify every remaining tracked set whose
   vector lies outside this span. Previously certified sets stay
   certified.

Stop successfully when a certified set is a fibre of some letter
(the inverse image of a singleton). This includes Q at time zero.
Stop inconclusively if a round makes no change.

**Theorem.** Success gives a reset of length at most 1+R. In
particular a total dimension at most n(n-2) gives the Cerny bound.

Indeed every newly certified set is ready. If a word maps Q into
the inverse image, append the witnessing letter to map Q into S.
Induction gives length at most the round number. The final fibre
costs one more letter. At each productive round the span of all
uncertified tracked vectors strictly decreases: it loses a vector
outside the span in step 2 and all surviving vectors belong to that
span. Thus there are at most R productive rounds. One may charge
the initial rank instead. This argument charges neither a separate
restart nor a new dimension allowance when size decreases.

## Directed pairs and an obstruction

For a combinatorial version choose at most n predicates per size,
using their truth values as coordinates. At a round use only
coordinate tests: a predicate certifies all its remaining sets
when each is ready. The same bound holds because this also drops
the rank, or simply because a productive predicate is used up.
This coordinate version may be weaker than the full span test.

In particular, choose a cyclic order and use its n successive pairs
x -> y at each size, testing x outside S and y inside S. The cyclic
order needs no relation to a permutation letter. The letter used
to prove readiness may depend on S, even within one predicate.
The total number of predicates is n(n-2). A convenient equivalent
test for failure of the coordinate version, in the absence of a
constant letter, is a family D of tracked sets satisfying both:

* D contains every tracked letter fibre.
* For each size-specific predicate true on some member of D, there
  is a member of D satisfying that predicate whose inverse images
  under **all** letters belong to D or have size at most one.

Indeed no member of D can be certified first. Conversely take all
uncertified sets on stabilization. This describes a failure of the
chosen predicates only. The iteration may have exponentially many
sets even with a quadratic number of predicates.

For the classical Cerny example, let g add one modulo n and let f
send n-1 to 0 fixing the others. Use the natural order. Once all
larger sizes have been certified, the edge n-1 -> 0 is ready at
the current size by f. Each successive edge is ready one round
later by g. Descending through the sizes gives the square. For
background on this family see the literature overview in
[Steinberg's averaging paper](https://arxiv.org/abs/0910.0410).

## An infinite family requiring an inverse decrease

For n>=4 put z=n-1. Letter a fixes z and sends every other point
to 0. Letter b cycles 1,...,z in order and sends 0 to z.
The automaton is strongly connected. The natural directed cycle
certifies a reset in four letters:

1. All sets missing just x for 1<=x<z contain the image of a.
   Each has its own edge x -> x+1 at size n-1.
2. Use z-1 -> z at size n-2. The sets omit z-1 and one other
   point. Those containing 0 contain the image of a. The remaining
   set omits 0 and z-1, and its b inverse omits just z-2.
3. The set omitting just z has the previous exceptional set as
   its b inverse. Use z -> 0.
4. Append a to send this fibre to 0. The word is abba.

No shorter reset exists. After a first letter the possible images
are {0,z} and Q without 0. Both are sent by a to {0,z}, and b
sends them respectively to {1,z} and Q without 0. None of these
second images collapses in one letter.

No inverse path from any singleton to Q can have nondecreasing
sizes throughout. The first increase must reach Q without z or
the pair {0,z-1}. From the pair, b drops to a singleton and a
gives Q without z. From Q without z, a stays put and b drops to
size n-2. Thus the inverse decrease cannot be discarded even if
arbitrarily long words are allowed.

## A limit already in degree four

Let a=(0,0,1,1) in image-list notation and let b cycle 0,1,2,3.
Then aa resets. Even allowing all ordered pairs as directed tests
fails in the coordinate version. Take D to be all pairs of states.
Both tracked fibres are in D. The only pair with a pullback of
size greater than two is {0,1}. Each directed test holds on two
pairs, so at least one of them has all pullbacks in D or of size
at most one. The obstruction applies. A test requiring both 0
and 1 inside the size-two set immediately resolves this example.

## Exhaustive and family checks

Run [the checker](check-global-cut.py) with Python 3.10+ and assertions
enabled. It compares the coordinate version with independent forward
image search on all unordered pairs of distinct letters giving
strongly connected synchronizing automata in degrees three and four.
It tests all cyclic orders up to rotation, using the same order
at every size. Each row counts labelled automata.

| n | total | cycle succeeds | all directed tests fail jointly | decrease necessary | cycle succeeds with decrease necessary |
|---|---|---|---|---|---|
| 3 | 120 | 120 | 0 | 0 | 0 |
| 4 | 9324 | 8568 | 612 | 408 | 288 |

Necessity of a decrease is checked by allowing all ready sets but
forbidding decreases. Omitting singleton intermediate sets loses
nothing for this test: start at the last singleton on a successful
inverse path. With decreases allowed the same argument gives the
exact reset length when all ready sets are certified immediately.

On the 756 remaining four-state inputs, using the full span test
over the two-element field on the same cycle choices succeeds on
60 more inputs. In a separate coordinate test on the 756, keep the four size-three
tests and choose four size-two predicates each requiring both points
of a prescribed pair inside. Some choice works on 708 of them.
The checker also verifies the classical and forced-decrease families
from n=4 through 11. These are finite checks, without formalization.
No universal feature choice or general reset bound is established.
