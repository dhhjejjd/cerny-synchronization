# Returning to a permutation and counting unresolved sizes

Consider a complete deterministic automaton on n states. Words act
in reading order. We use a prefix P taking the state set into a set
C of size m >= 2. A word w of positive length acts on C as a
permutation pi. A finite list of nonempty return words acts by maps
f from C to C of arbitrary ranks. All costs below count original
letters. Synchronization is not assumed.

For context, the third-party [recurrent-state criterion, revision
607af47](https://github.com/wzcxykcywl233/cerny-proof-notes/blob/607af47697a672ff97bfcc284deea6d4ad98da11/recurrent-core.md)
uses a single letter, returns of rank m-1 and a strongly connected
graph of shifted defects. We use its averaging idea with cycle
totals, then use [propagation](bridge.md) and count the sizes still
unresolved at each cost. The argument below is self-contained.
See also Berlinkov and Szykula on [short low-rank words](https://arxiv.org/abs/1412.8363).

## A sufficient condition with graded costs

For a map f on C put h_f equal to its indegrees on C minus one,
a real column. Write g_* for pushforward, summing over fibres.
Assume there are positive weights lambda_f such that for every
cycle O of pi,

    sum_f lambda_f sum_{x in O} h_f(x) = 0.                 (1)

Choose a nonzero polynomial with strictly positive coefficients
at all degrees 0 through D whose evaluation at pi_* averages each
cycle up to a common factor. One choice is the product of
1+z+...+z^(l-1) over distinct cycle lengths l. Each factor
averages on its own length and all other factors preserve constants
up to their value at one. Thus D <= m-s for s cycles. If all
lengths divide a common length l one can use just that factor.

Let L bound the return lengths, e=|w|, and put

    V_0 = span of pi_*^j h_f for all f and 0 <= j <= D.

Use as generators the returns and w with their actual lengths.
Let V_i be the span of u_* V_0 over products of these generators
of total cost at most i, including the empty product. For i>=0
let N_i count the distinct cardinalities from 2 to m-1 represented
by indicators orthogonal to V_i.

**Theorem.** Suppose some return has a collision and N_i eventually
vanishes. Then a reset exists with length at most

    |P| + L + (m-2)(L+eD) + sum_{i>=0} N_i.                 (2)

It suffices to know upper bounds for N_i. One can also start with
a particular fibre of size b>=2, replacing the first L by that
return's length, m-2 by m-b and counting sizes only from b onward.

**Proof.** The columns defining V_0 have a strictly positive
dependence by (1) and the polynomial coefficients. Every indicator
detecting V_0 therefore pairs positively with one of those columns.
This is exactly a gain under an inverse return followed in forward
order by j copies of w.

For a proper target of size at least two let i be the first level
detected. Choose u of cost at most i for which its pullback detects
V_0. This pullback has unchanged size. Indeed h_w=0 on C, and for
nonempty u the identity h_(fg)=g_* h_f + h_g expresses h_u as a
sum of one-generator imbalances pushed through proper suffixes.
Each suffix costs at most i-1, so the target annihilates every term.
The empty case is immediate. Prepending the positive-gain block to
u gives an expansion within L+eD+i.

Start at the output of a collision, pull back through its return,
then repeatedly expand until all of C is covered and prepend P.
Each attained size needing i extra letters occurs in N_0 through
N_(i-1), and distinct expansions start at distinct sizes. This
proves (2). In particular multiplication by an expensive return
is charged only where the cheaper words have failed.

## A rank test for a single letter

Let w be a letter, C its periodic points, H its maximum transient
depth, P=w^H, and take returns of the form f w^H for letters f.
Then L=H+1 and n>=m+H. Assume (1), a collision and that the
eventual space is the full zero-sum space. Put

    d=m-1-dim V_0,     B(d)=2^(d+2)-4-2d.

If there are at least two cycles and B(d)<=m-2, the Cerny square
holds. More precisely one may use

    rt <= mH+(m-1)^2 - (s-1)(m-2) + (H+1)B(d).              (3)

Indeed, restricting to products of at most j generators, dimension
increases at least once per step until full. Otherwise the span is
invariant. Consequently the orthogonal complement at cost jL has
dimension at most d+1-j for 0<=j<=d. Projection on independent
coordinates bounds the number of binary columns by 2^(d+1-j).
Removing both constants and summing the resulting bounds for
j=0,...,d-1 costs at most L B(d). Substitute D<=m-s into (2).
The square at n=m+H exceeds the first two terms mH+(m-1)^2 by
H(m+H-2), which together with (s-1)(m-2) pays the stated allowance.
Full eventual span is a checkable hypothesis, not an inference
from synchronization of the original automaton.

## Two equal cycles with half the directions initially missing

For odd p>=5 let C consist of X_i,Y_i modulo p, with m=2p.
The letter a adds one on both cycles. Add a chain of H>=0 states
leading under a to X_0, with the top at distance H. Define the
return f on C by

    X_0 -> X_0,    Y_0 -> Y_0,
    X_i -> Y_i,    Y_i -> X_i   for i nonzero,

except that Y_2 goes to X_0 and Y_3 to X_1. Realize f by b a^H:
on C take b to be f followed by rotation by -H, except that
when H>0 send X_0 to the chain top. On the chain b goes to X_0.
This binary automaton is strongly connected by the two cycles,
crossings and access to the chain. The return has rank m-2.
Neither of the two one-letter choices followed by a^H gives a
rank m-1 map on C.

The only nonzero imbalance is supported on X with polynomial
1+z-z^2-z^3=(1-z)(1+z)^2. Hence (1) holds and the rotations
span exactly the zero-sum space on X, since among p-th roots only
one is a zero of the polynomial, namely 1. Thus d=p. The rank
test alone is too expensive.

At cost L, pushing this space through f gives the zero-sum space
on {X_0} union {Y_i : i nonzero}. Together the two spaces give
all differences off Y_0. Earlier products involve only rotations.
Thus the only proper nonempty binary survivors at L are the
singleton Y_0 and its complement. One more rotation fills the
entire zero-sum space. In particular N_L=1 and N_(L+1)=0.
Using D=p-1 gives

    rt <= H+L+(m-2)(2L+p-1)+1
       = m^2/2 + (2m-2)H < (m+H-1)^2.

The difference is H^2 + m^2/2 - 2m + 1
after collecting terms. This argument allows arbitrary chain
length despite d growing linearly.

## Reproduction and limits

Run [check-returnlevels.py](check-returnlevels.py) with Python 3.10+
and assertions enabled. It checks the return and ranks, builds
actual reset words and applies them to all states for odd p from
5 through 31 and H in {0,1,p,2p+1}. For p=5,7 it also enumerates
the surviving binary columns. These are finite checks without
formalization. The proof does not supply balanced returns or a
sufficient propagation budget for every automaton.
