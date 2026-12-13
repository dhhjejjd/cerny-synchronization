# Growth when each return forgets the input cycle

Let P send the whole state set into C. A nonempty word w induces
a permutation pi of C with cycles of lengths l_1,...,l_s.
A nonempty list of return words maps C into itself. Write f for
a return action, L for the largest return length and e for |w|.
Assume the following.

* For each f, the pushforward of the uniform probability on any
  one cycle is the same distribution mu_f, independent of the
  input cycle. Different f may have different distributions.
* The maps pi and the returns synchronize C.

Put g=gcd(l_1,...,l_s). Every entry of mu_f is an integer multiple
of 1/g since its denominator divides every cycle length. Let M be
the largest entry over all returns, multiplied by g. Write tau(l)
for the number of positive divisors of l and set

    K = sum_i (tau(l_i)-1).

Take D so a positive weighted average of the powers 0 through D
of pi averages uniformly on each cycle, with every weight positive.
One may take the least common multiple of the lengths minus one,
or the sum of l-1 over distinct lengths l by convolving uniform
averages as in [return levels](returnlevels.md).

**Theorem.** A reset word exists of length at most

    |P| + L + (g-M) K (L+eD).                                (1)

There is no prescribed ratio of crossings between cycles. The
distribution hypothesis is a structural restriction on the fibres,
so this is complementary to [the traffic result](neutral.md).
Related methods include [stationary extension](weighted-levels.md)
and Berlinkov and Szykula's [induced automata](https://arxiv.org/abs/1412.8363).
Here the distribution used for a target may change after each
growth step. The number of blocks is controlled by rational
rotation modules rather than the number of states.

## Consequences for a letter

Let a be a letter with maximum transient depth H and periodic set
C. Take P=a^H, w=a and returns b a^H for selected letters b.
Thus L=H+1. Under the two assumptions above the Cerny bound holds
in each of these cases.

* Any s>=2 cycles of the same prime length p. Here g=p, D=p-1
  and K=s, so the bound is at most

      2H+1+s(p-1)(H+p) <= (sp+H-1)^2.

  For example each return can map every cycle bijectively to
  the same p-point set for that return, using different bijections.
  Repeated outputs with the same multiplicities are allowed too.
* Two cycles of lengths p and 2p, with p prime. Here g=p, D=2p-1
  and K<=4. The bound is at most

      2H+1+4(p-1)(H+2p) <= (3p+H-1)^2.

The two differences are H^2+(sp+s-4)H+sp((s-1)p-1)
and H^2+2pH+p^2+2p respectively. The number of states is at
least the total cycle length plus H. For H>0 synchronization of
the induced maps is an extra condition on the chosen returns.

## A filtration of actual distributions

Use rational columns. Write A for averaging within each cycle,
J=I-A, and T for pushforward by pi. The distribution assumption
gives, for every probability column v,

    f_* A v = mu_f.

Call a block a rotation followed by a return, w^j f in reading
order with 0<=j<=D. For i>=0 take all probabilities obtained
by starting with any mu_b and applying at most i blocks. Let V_i
span all rotations of their projections Jv. The first D+1
rotations already suffice. Indeed if q is the averaging polynomial,
then (T-I)q(T)=0, providing a recurrence of order D+1.

The spaces are increasing and satisfy

    V_(i+1) = V_0 + span{ T^j J f_* x : x in V_i, all f, j>=0 }.

For the inclusion from left to right, separate the input into
its cycle average and its projection. For the converse, a generator
with x=T^k Jv for k<=D comes from subtracting the projected mu_f
from the projected output of the actual block w^k f, then rotating.
The recurrence covers larger k. Thus equality at one stage is
permanent.

Each strict increase uses at least one of K rational irreducible
summands, counted with multiplicity. Indeed on a cycle of length l
the cyclic shift has module Q[z]/(z^l-1), splitting by the distinct
cyclotomic factors. Removing constants leaves tau(l)-1 simple
summands. Equivalently, project onto each cyclotomic component by
rational polynomials in T and count dimensions over its cyclotomic
field. These dimensions add to K on the full space of within-cycle
zero sums. Each V_i is invariant under T, so any strict inclusion
increases this count. If V_0 is zero, the recurrence stays zero.
Otherwise stabilization is reached by V_(K-1) for K>=1.

## Growth with a changing measure

Fix a return f and a target S in C with 0<mu_f(S)<1. There must
exist a starting distribution mu_b, at most K-1 preceding blocks,
and a final rotation and return w^j f such that the resulting
probability of S differs from mu_f(S).

Indeed if the terminal functional x -> 1_S paired with f_* x
annihilates the eventual V, every such probability equals mu_f(S)
at every length, by f_* A v=mu_f. This contradicts taking a reset
of C by the induced maps and appending f. Arbitrarily long runs
of rotations before a return are covered by the same invariant
spaces, using the recurrence. Conversely any nonzero evaluation
on V_(K-1) is witnessed by an actual preceding distribution v
and one of the first D+1 rotations of Jv. The case K=0 has
g=1 and no intermediate target.

Keep that preceding distribution fixed. Averaging the final
rotation gives exactly mu_f(S). Since all weights are positive
and one evaluation differs, some j gives a strict increase.
Thus a word u of at most K blocks satisfies

    mu_b(u^(-1) S) > mu_f(S).

Start with a singleton of mass M/g for a maximizing return.
Replace the target by its inverse image under u and the current
measure by mu_b. Each step gains at least 1/g, hence at most
g-M steps are used. At mass one the target contains the entire
image of the current return, because its support equals that image.
Prepend this return and P. Counting all blocks gives (1).

## Why a second block can be necessary

Take pi=(0 1 2)(3 4 5) and f=(0,1,3,0,3,1) in image-list notation
for f. The common output is uniform on {0,1,3}. The target {1}
has mass 1/3 after each single block from that distribution.
The first two points of the support have different successors
under f, and rotating the support once then applying f gives
the list (1,3,3). Rotating this list twice then applying f
gives (0,1,1), of mass 2/3 at 1. The checker also verifies
synchronization by pair reachability. Here K=2 is attained for
this target, with no claim of sharpness for the full reset length.

## Reproduction and limits

Run [check-orbitlaw.py](check-orbitlaw.py) with Python 3.10+ and
assertions enabled. It samples 600 instances over six cycle
patterns, with one or two returns. For each of the 582 passing
pair reachability it checks all proper nonempty subsets of every
return support, builds a reset and replays it on a lifted automaton
with a transient chain of height 0 through 3. The six-state example
is checked separately. These are finite checks without formalization.
Arbitrary return distributions and the general conjecture remain open.
