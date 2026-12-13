# Neutral returns complete the two-to-one traffic case

Let a have exactly two cycles X,Y, each of prime length p >= 29,
and maximum transient depth H. On C = X union Y let pi be the
rotation given by a and f the return induced by b a^H. Suppose
2r points of X go to Y under f and r points of Y go to X, r>0.

**Theorem.** If pi and f synchronize C then the reset threshold
of the whole automaton is at most

    (2p+H-1)^2 <= (n-1)^2.

This removes the extra imbalance assumption in the
[previous two-cycle result](massprime.md). In particular, for
H=0 and alphabet {a,b} the only synchronization assumption is
synchronization of the original input. For H>0 synchronization of
the induced maps can be stronger. No claim is made for arbitrary
traffic ratios.

Weight X by 1 and Y by 2. Write h=f_*w-w, using pushforward
of the weight vector. The two cycle sums of h vanish separately.
On X the imbalance cannot vanish identically, since some Y point
maps to X with weight two. If h is nonzero on Y as well, apply
[the previous theorem](massprime.md). It remains to handle

    h restricted to Y is zero.

In this case we prove the bound without assuming synchronization.
The proof even allows odd composite p>=29 provided the translates
of the X component span the zero-sum space on X. This span holds
for prime p by irreducibility of the prime cyclotomic polynomial,
as in the previous note.

## The two moves

A target with x points on X and y on Y has mass M=x+2y.
We construct a word backwards, taking inverse images on C.
A rotation by j followed in inverse order by pullback through f
means prepending b a^(H+j) at cost H+1+j.

If 0<x<p, the gains as j ranges from 0 through p-1 are the
pairings with translates of h. They sum to zero and cannot all
vanish by the span hypothesis. Take the first strictly positive
gain. This costs at most H+p.

Call x=0 or x=p a boundary. Every rotation and return preserves
mass on the boundary. Each Y output has total incoming weight two,
so it receives either one Y point or two X points. Let D be the
set of outputs of the second kind. Then |D|=r and there are 2r
distinct X points above D. Also 2r<p because p is odd.

For a nonempty proper boundary target take the following neutral
move, then apply the positive move just proved.

* If x=0, rotate the Y subset backwards until it meets D.
  Pulling back by f now gives between 2 and 2r points on X.
* If x=p, do this for the complement. The new X count lies
  between p-2r and p-2.

For a set of size q>0 the rotation wait is at most
max(0,p-q-r+1). Indeed the union of D and its first j forward
translates has size at least min(p,r+j). Each additional shift
grows a proper union, since adding its one-step translate cannot
leave a proper nonempty set invariant on a cycle. Once the union
has more than p-q elements a hit is forced.

Start with a singleton in D, of mass two. Its neutral move has
zero rotation wait. Strict mass growth after at most two moves
reaches the full set. Prefix a^H to reset the original input.

## Accounting before savings

There are at most 3p-2 positive moves. Count only targets at the
start of an expansion, before any neutral move. Each mass occurs
at most once. The boundary possibilities have distinct masses,
even for x=0 and odd for x=p. Reserve these neutral costs:

| Boundary | Range | Reserved cost |
|---|---|---|
| x=0 | y=1 | H+1 |
| x=0 | 2 <= y <= p | H+1+p-y |
| x=p | 0 <= y <= p-1 | H+1+y |

The sum of the rotation allowances is (p-1)^2. With the prefix
and positive moves the budget becomes

    H + (3p-2)(H+p) + 2p(H+1) + (p-1)^2
      = (2p-1)^2 + (5p-1)H.

The amount still to save is H(p+1-H). If a boundary is not
visited, its entire reservation is available, even if its mass
is attained by an interior target.

## Many crossings

If 4r >= p-1, the improved rotation wait saves min(r-1,k)
on each reservation with rotation allowance k, whether visited
or not. Apart from the initial zero allowance the two lists run
from zero through p-2 and zero through p-1. The total saving is

    (r-1)(2p-r-1) >= (p-5)(3p-1)/8
                   >= (p+1)^2/4 >= H(p+1-H).

The middle comparison uses p>=29.

## Few crossings

Let 4r < p-1 and p=2t+1. For z=1,...,t pair the boundary
(x=0,y=t+z) with (x=p,y=z). Their masses are consecutive in
that order. They cannot both be visited. Indeed the neutral move
at the first leaves at most 2r points on X. Under the positive
move at most r new Y inputs can come from X outputs, so the
Y count increases by at most r. Reaching x=p would therefore
increase mass by at least p-2r-2r>1. This skips the second mass.

The two rotation allowances in this pair are t+1-z and z. Thus
these disjoint pairs save at least

    t(H+1) + sum_{z=1}^t min(z,t+1-z)
      = t(H+1) + floor((t+1)^2/4).

This suffices since H(t+2-H) <= floor((t+2)^2/4) for integral H
and t + floor((t+1)^2/4) >= floor((t+2)^2/4) for t>=1.
This proves the theorem.

## Reproduction

Run [check-neutral.py](check-neutral.py) with Python 3.10+ and
assertions enabled. It generates three return maps at every
admissible r for p=29,31,37,41 with zero imbalance on Y. For
five chain heights it constructs and replays words on the original
states, giving 1,005 replays. At p=5,7 it tests every nonempty
proper target for one sampled map per r. It also checks the
accounting identities through p=599. These finite checks are not
a proof-assistant formalization. The scope of the composite case
is only the neutral branch under the stated span hypothesis.
