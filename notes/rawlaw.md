# Averaging raw words before a single return

Let Q be a complete synchronizing automaton on n states. Choose C of
size m>=2 and a word P of length H taking Q into C and permuting C.
Let a letter a permute C with every cycle of the same prime length p.
No restriction is imposed on a outside C. Put h=n-m.

Start with one unit at each point of C. For each j=1,...,n-1 choose
a positive probability distribution on all words of length j. After
the random word apply P **once**. Assume the expected mass of each
cycle is p. The distributions need not be consistent across lengths.
For independent letters with fixed probabilities one can test this
by ordinary matrix powers.

**Theorem.** Under this condition

    rt <= h+1 + 2H + (m-2)(n+H).

In particular H<=h gives the Cerny bound, with slack at least h(h-1).
One can take C to be the periodic points of a and P the power of a
at the maximum transient height. More generally one may use an
unrelated short return word. The basins need not form a congruence.
The maps on C obtained by appending P to each letter need not even
synchronize together with the rotation. In exchange, the average
condition tests more than the one-letter traffic in [Balanced
returns](balanced.md).

The argument uses the rational prime cycle calculation of
[Steinberg](https://arxiv.org/abs/1005.1835) and the dimension method
of the [averaging lemma](https://arxiv.org/abs/0910.0410).
We give the full counting argument.

## First collision

Write x for the initial mass column and w_* for pushforward by a word.
The linear map P_* from rational columns on Q onto columns on C has
kernel dimension h. Until the first j for which P_* w_* x differs
from x on C for some length-j word w, all columns w_* x lie in the
preimage of the line spanned by x, of dimension h+1. Here and below
we identify columns on C with their zero extensions when needed.
The spans over words up to each length start in dimension one and
grow strictly until detection. Indeed equality at successive lengths
implies invariance under every letter, and a reset gives detection.
Thus j<=h+1. The map wP on C has a fibre of size at least two.

## A gain from any proper nonempty target S in C

On C center the indicator of S by subtracting |S|/m. Pull its
rotates back to Q along P. Let d be the dimension of their span.
Since P is onto C this is the dimension before pullback as well.
For a union of cycles d=1. Otherwise d>=p-1, since projection onto
a cycle cut by S gives a nonconstant vector whose successive
differences under rotation span the zero-sum space on that cycle.
Indeed the rotation on that space has irreducible minimal polynomial
1+X+...+X^(p-1).

Some raw word w sends x to a column pairing nontrivially with one
of these tests, since a reset does so. For the shortest such length j
we have 1<=j<=n-d by the same strict growth argument in the common
kernel of dimension n-d. Equivalently at least one of the gains

    |{i in C : i w P a^t belongs to S}| - |S|,   0<=t<p

is nonzero. At this length, average over the given words and then
uniformly over t. The final expected mass is one at every point
of C, so the mean gain is zero. Full support forces a positive gain.
For a union of cycles take t=0. Otherwise j+t<=n-d+p-1<=n.
Thus a single expansion costs at most n+H.

Start at the first large fibre, prepend at most m-2 such expansions
and finally prefix P to bring Q into C. This proves the formula.
At H=h the difference from the square is exactly h(h-1).

## A weaker linear test and a general budget

Let A denote averaging within cycles and let

    z(w) = P_* w_* x - x    on C.

At length j it suffices that a strictly positive weighted mean of
A z(w) lie in the span of A z(u) for shorter words u. Indeed all
shorter gains for every rotation vanish at first detection, so the
mean pairing still vanishes. This test allows nonzero average drift
in directions already seen. To compute the shorter span, propagate
the span of w_* x for lengths below j and apply the linear map
y -> A P_* y - (sum y/m)x. Only the target-independent mean needs
to be checked for a proposed distribution.

More generally take any list of words permuting C with a positive
weighted average operator A, including the identity word. Use that
list in place of the rotations. For each S let d(S) be the dimension
of the centered pullbacks and L(S) the maximum of the shortest
representative lengths within the list for each distinct pullback.
The same proof, retaining the weaker test, gives

    rt <= h+1 + 2H + sum_{k=2}^{m-1}
          (n+H + max_{|S|=k} (L(S)-d(S))).

Thus a deficit at one size can be paid by savings at others. This
also applies to lists made of reflections and their products, but
does not guarantee small enough total cost for general reflections.

## Splitting basins with no synchronizing padded system

Take s>=3 cycles of length p and one transient T_i above position
zero in each cycle i. The letter a rotates and sends T_i to that
position. Use P=a. A letter b takes the entire basin i to T_i.
For each j add c_j sending every periodic point in row i to its own
row's position zero and every transient to position zero in row j.

Every padded letter preserves each row on C, whereas b c_j resets Q.
Each c_j splits every basin other than j. Under uniform independent
letters the initial law and the average transition are invariant
under simultaneous permutations of the rows, so expected cycle totals
after P are equal at every length. All one-letter traffic deviations
on rows vanish. This example separates the hypotheses even at rank
zero for those deviations.

[Python checks](check-rawlaw.py) use exact integer averages and
subset searches for four family members and 250 nine-state trials.
In 182 synchronizing trials they check every proper nonempty target,
the first collision and the reset bound. The other trials only test
the average condition. Run Python 3.10+ with assertions enabled.
These checks do not formally verify the proof. The obstruction left
open is a first detectable change with only losses and no suitable
positive mean. No general square bound is claimed.
