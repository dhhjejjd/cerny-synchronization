# A boundary test without an exchange letter

Consider a complete automaton on Z/n with two reflection letters.
Rescale so their offsets differ by one. Write h_w for the indegrees
of a word w minus one, and w_* for pushforward, summing over fibres.
Let K_d be the cone of nonnegative real combinations of the h_w for
|w| ≤ d and let L_d = K_d ∩ (−K_d). This is a linear space.

**Boundary test.** Suppose that for some adjacent x,x+1 every binary
column orthogonal to L_d has equal entries at x and x+1. Then a
proper nonempty target S with longest cyclic run of equal bits b
expands by inverse image within b+d−1 letters. In particular the
automaton synchronizes and its threshold is at most

    (n−1)² + (n−2)(d−1) − floor(n²/4) + 1.

This proves the Černý bound if d−1 ≤ n/4. It suffices to find
e_(x+1)−e_x in L_d. The binary condition can also be tested by
finding a vector of L_d with a single positive coordinate x and
a negative entry at x+1: a binary column averaging the same value
as its entry at x must agree on all the negative coordinates.

**Proof.** Words of length at most b−1 in the reflections realize b
consecutive offsets of a common sign. Use rotations in both directions
for odd b and alternating reflections for even b. If x and x+1 had
equal bits in all placed masks, b+1 successive bits would agree.
Choose a placement separating them. Its mask is not orthogonal to
L_d. Some vector of L_d pairs positively with it, since both signs
are available. In a nonnegative representation at least one actual
word has strictly positive gain. Prepend it to the placement.

The test therefore gives an expansion from every proper nonempty
target. In particular there is a singular letter and we may begin
at a singleton with a one-step inverse collision. At each subsequent
size k use b ≤ n−min(k,n−k). Charging all sizes from 2 to n−1 gives
the bound by summing the minimum. This includes skipped sizes.

## Building the test by linear algebra

Let f be a letter with nonzero h=h_f of period dividing m, where m
divides n. Let V be the span of all cyclic translates of h. Then

    V ⊆ L_m,       V + f_*V ⊆ L_(m+1).

Indeed the m consecutive placements after f give imbalances summing
to zero. Each negative is the sum of the others. The common sign
may reverse the sequence, which leaves the real cyclic span unchanged
by Fourier decomposition. This proves the first inclusion.

More generally, if h_g belongs to L_d for a letter g, then
g_* L_d lies in L_(d+1). For v in L_d write v as a nonnegative sum
of imbalances. Apply g_* using g_* h_w = h_(wg)−h_g. The correction
is available in the cone, and doing the same for −v proves the claim.
Thus a small matrix test using h, its shifts and their pushforwards
can suffice without enumerating words. When all letter imbalances
belong to L_d the same step can be iterated with arbitrary letters.

Consequently the hypotheses of the [adjacent exchange bound](adjacent-transfer.md)
can be weakened. Replace the exchange letter by the binary boundary
condition on V + f_*V. The bound b+m follows as above. The sharper
case n=3m, m=3^u q^v with u,v positive and q prime at least 11,
also carries over when h detects order m. Indeed targets sharing a
frequency with h still expand in m by correlation, and the argument
for the remaining long runs uses only the missing primitive order
and the bound b+m. No exchange permutation is needed.

## A family with just one singular letter and two reflections

Take n=11·3^a for a ≥ 4 and m=297. Use reflections −x and 1−x.
As in the earlier example let h be the sum of two repeated lists:

    period 33:    (1−X³)(1−X^11)
    period 297:   X(1−X^27)(1−X^99).

The supports are disjoint modulo 3 and the only active orders are
33 and 297. On the entire state set choose **any** bijection from
the positions where h=−1 to those where h=1. The third letter f
maps each negative position to its chosen partner, cycles the three
individual points 18 → 19 → 20 → 18, and fixes everything else.
The three points have h=0. Thus h_f=h and f has rank 277n/297.

Let v(y)=h(y−4). The two lists give v=0 at every negative position
of h and (v(18),v(19),v(20))=(1,0,0). Hence independently of the
chosen bijection,

    f_*v − v = e_19 − e_18.

This proves the boundary condition and the square bound for this
whole family. No word acts as an adjacent transposition: any word
using f is singular, and a nonidentity dihedral permutation in this
odd degree fixes at most one point.

The previous full-layer cost issue persists. The displayed difference
has every nonconstant frequency, so f_*v has every frequency outside
the two active orders. As v lies in their sum, every remaining order
is one transfer away. The [layer estimate](adjacent-transfer.md)
with initial allowance 296 and the exact initial size count still
exceeds the square by 16n+15,689. These are the same numerical
budgets, now for a three-letter alphabet.

| n | rank of f | layer estimate | boundary estimate |
|---|---|---|---|
| 891 | 831 | 822045 | 790415 |
| 2673 | 2493 | 7198041 | 6146640 |
| 8019 | 7479 | 64432317 | 50593284 |

## The early condition is not automatic

For n=4k+3 with k ≥ 1 take the same two reflections and the letter sending
only 0 to z=(n−1)/2 and fixing all other states. This synchronizes:
rotation conjugates merge x into x+z for every x, and gcd(z,n)=1.
Along the cycle of step z successively move each accumulated image
into the next point.

For d=1+floor(n/4) and |w| ≤ d, expand h_w as the sum, over occurrences of
the singular letter, of e_z−e_0 pushed through the remaining suffix.
Each suffix has length at most d−1. The positive point stays within
cyclic distance d−1 of {z,−z}, since the reflections increase this
distance by at most one and the point cannot reach 0. The negative
point stays within distance d−1 of 0 until it is sent to z. If that
happens, both points thereafter belong to the far region, so their
contribution has total zero there.

Nevertheless the **last** occurrence contributes one to the total
on the far region and every other contribution is nonnegative in
that total. The two regions are disjoint since 2 floor(n/4)<z. Thus a single functional
is strictly positive on every nonzero generator, and L_d=0. The
boundary condition fails for all d with d−1 ≤ n/4,
even though the [rank n−1 theorem](reflection-span.md) applies.

## Checks and remaining question

Run [the checker](check-boundary-cone.py) with Python 3.10+. It checks
36,640 local boundary tests and two bijections per displayed degree,
including the imbalance of f followed by rotation by four followed
by f. It also tests the separating functional for k=1 through 7. The table gives upper estimates only. The proof has no formal
verification. A complementary test for automata with slow growth of
the cone is still needed. The general two-reflection problem remains
open here.
