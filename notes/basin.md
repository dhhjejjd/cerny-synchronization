# Lifting a reset through one prime cycle

Let a complete synchronizing automaton on n states have a congruence
with s classes. Thus each letter sends any one class into a single
class. Let R be the reset threshold of the quotient. Pick a class B
in its unique terminal strongly connected component. Suppose a letter
a cycles a set A of prime size p inside B, and a word v of length H
sends B into A. Words act on the right.

**Claim.** The reset threshold is at most

    R + s-1 + H + (p-1)(n+H-1).

Consequently R <= (s-1)^2 and H <= n-p-s+1 suffice for the Cerny
bound. Indeed put h=n-p-s+1. Substitution leaves slack
(s-1)(p-2+2h) + h(h-1), nonnegative for integral h >= 0.

The prime-cycle argument follows [Steinberg](https://arxiv.org/abs/1005.1835).
The extra point is to allow excursions through other classes, with
no assumption on how they return individually. For broader context
on minimal counterexamples see [Rodaro and Venturi](https://arxiv.org/abs/2612.02285).
We make no priority claim.

## A short singular map on A

On rational state masses use the linear test that restricts to B,
pushes forward by v to A, then reduces modulo constant columns on A.
If Av differs from A, v already gives a singular self-map of A.
Otherwise the test has rank p-1 since v permutes A.

Start with unit mass at each point of A and zero elsewhere. Some word
makes the test nonzero. Indeed reset the whole machine and follow a
quotient path to B. Such a path exists since any reset class is
reachable from every class, hence in the unique terminal component.
The resulting point mass of weight p survives the test.

The span of all pushed columns up to length j starts in dimension one.
Equality at successive levels makes it invariant under every letter.
Thus before first detection each increase is strict, and the kernel
has dimension n-p+1. First detection occurs by length n-p+1.
For a detecting word u the whole of Au lies in B by congruence.
Hence uv acts on A with nonconstant indegrees, giving a singular
self-map w of length at most n-p+1+H. This includes the earlier
case w=v.

## Expansion and induction

Let d be the indegrees of w on A minus one. This nonzero rational
zero-sum vector has cyclic translates spanning the zero-sum space.
Indeed in the polynomial model modulo X^p-1 its gcd with X^p-1
is X-1, since the other factor is irreducible and d is nonconstant.
For any proper nonempty subset of A the sums over that subset of
the translates therefore cannot all vanish. They total zero, so one
is positive. Taking inverse image in A under w followed by at most
p-1 rotations expands the subset. For the first expansion choose a
singleton of indegree at least two, saving all p-1 rotations.
At most p-1 expansions, prepending each new word, cost at most

    (p-1)(n-p+1+H) + (p-2)(p-1) = (p-1)(n+H-1).

Prefix a quotient reset, a path of length at most s-1 to B and v.
This proves the claim.

For 1<s<n a smallest counterexample must therefore lack such a B
and short v, since its quotient satisfies the bound by minimality.
In particular take the basins of the cycles of a (states eventually
entering the same cycle). If these form a congruence, one prime
cycle in a terminal quotient vertex suffices for the reduction.
Use v=a^H with H the maximum height in that basin, at most |B|-p.
Other cycles may have arbitrary lengths.

In the [balanced setting](balanced.md) with equal prime cycles and
invariant basin partition, balance gives a doubly stochastic average
on the quotient. Indeed d_f is p times the difference between the quotient
indegree vector and the all-ones vector. Assume the selected letters together
with a synchronize the original machine. The quotient bound then
holds unconditionally. To see this, include the identity action of a
with positive weight and normalize. For any proper nonempty target
on the quotient, push the all-ones vector and subtract its initial
value. Some word gives nonzero pairing with the target by reset.
The uncentered span grows from dimension one until detection
(pair with the centered target), so length s-1 suffices. At that
exact length pad with identities. The mean pairing is zero under
independent letters, so some word expands. Iterate from a singleton.
This handles arbitrary heights and deviation ranks under congruence.

## Why the short word can need consecutive letters

Use two p-cycles X and Y indexed modulo p and a transient T with
Ta=X_1. Let b send both rows at i to X_i except X_0 b=T, and
Tb=X_1. Let c send both rows at i to Y_i and Tc=Y_0. The basins
form a congruence. Both ba and ca are injective on each row, yet
bba merges X_0 and X_1. Since b sends everything into the X basin,
the preceding expansion argument with w=bba gives synchronization.

## Exact cost of waiting after every letter

Take s=2k+1, k>=2. On residues modulo s use g adding one, b sending
0 to k and fixing the rest, and c sending k to 0 and fixing the rest.
The exact threshold is k^2+2k.

Read inverse images from a singleton, adding t to current labels
after t inverse rotations. Rotations then leave these moving labels
unchanged. The only available edge joins t and t+k, in the cycle
ordered by step k. Either endpoint can copy the membership of the
other. For a lower bound ignore losses, retaining the union after
each operation. This dominates the actual set by monotonicity and
grows a connected interval. After first growth along edge t0, the
next edges on the positive side have starting labels t0+ik, and
on the negative side t0-ik, for successive i starting at one.
Until coverage each addition can be assigned to its incident side,
including the final addition. Successive growth times on each side
are separated by at least k or k+1 respectively, counting from t0.
Of 2k-1 further additions one side needs at least k, forcing at
least k^2 rotations besides 2k copies. Conversely start at k, use
inverse b at zero, inverse c at ik for i=1,...,k and inverse b at
i(k+1) for i=1,...,k-1 in chronological order. These extend the
two ends to cover all vertices by time k^2.

Lift each vertex to a p-cycle of a with a chain of H additional
points entering cycle 1. Choose one representative per basin,
the chain top in basin 1 if H>0 and a cycle point elsewhere.
Each of g,b,c maps every input to the representative of its
quotient destination. The machine is strongly connected by g and a.
It is balanced with deviation rank one since b and c have opposite
deviations and g has none. Its threshold equals the quotient's by
projection and by lifting the displayed word, whose last letter
lands at a single representative.

If only a and the blocks g a^H, b a^H, c a^H are allowed, even
starting on the periodic points, the exact cost is
(H+1)(k^2+2k) by the same projection and lift. Each block really
needs H steps for a uniform return from all periodic points.
For p=2 and H=s, n=6k+3. The excess over the square is
2k^2(k-15)-20k-4, positive for k>=16. At k=16 the raw cost is
288 and the restricted cost 9792 against a budget of 9604.
This obstruction concerns compulsory full waits only.

[Checker](check-basin.py) uses Python 3.10+ with assertions enabled.
It checks small exact distances, schedules through k=50 and the
short witness on a five-state family. These finite checks do not
formalize the proofs. The general case where a letter splits a
basin across destinations remains open here.
