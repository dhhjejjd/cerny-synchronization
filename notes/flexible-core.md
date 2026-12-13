# Returning to a prime cycle without fixed labels

Let a complete deterministic automaton on n=k+m states contain a
k-element set H, k prime, m>0. Suppose:

* a letter c cycles H, with no restriction on its other values;
* some letters B fix H pointwise, and from each outsider every point
  of H is reachable using B;
* some word sends H to a set meeting both H and its complement.

Synchronization is **not assumed**. The last hypothesis is equivalent
to H not being a class of any congruence: identify states if every
word, including the empty word, sends them to the same side of H.
This is a congruence, and if H never splits it is one class.
Conversely images of a congruence class lie in a single class.

Put j=min(t,m) and C(t)=jm-j(j-1)/2. Then the automaton synchronizes
and its reset threshold is at most

    C(m) + (k-1)(n-2 + C(k-1) + k-1).                         (1)

In particular the Cerny bound holds for

    m >= 2(k-1)(k-2)+2.

Unlike [selective return](selective-return.md), the proof exploits a
choice between destinations. It makes no fixed-label assumption. The
reachability requirement is different, so neither test replaces the
other. No hypothesis concerns the action of extra letters.

## From a split to a singular map

Let d be the length of a shortest word splitting H across its boundary.
Start from the partition into H and its complement. In round i use
the equivalence testing membership in H after all words of length at
most i. The next round refines by the letter preimages of the current
partition. A stationary round forces permanent stabilization, so there
are at least d strict refinements from two classes. Thus d<=n-2.

After this word choose any occupied h in H. There are r distinct
occupied outsiders with 1<=r<=min(m,k-1). The shortest B-path from
this set to h has length at most m-r+1. No internal point can be in
H, since H is fixed pointwise, or among the r starting points, by
minimality. The path is simple. Apply it to the entire image. At
least one outsider merges with h. Continue routing to h until none
remain. At each step the number still outside drops by at least one,
so the total return cost is at most C(r). The resulting word v maps
H into itself with rank strictly less than k on H and has length
at most d+C(k-1). Likewise all of Q can be sent into H within C(m).

## Using the collision repeatedly

Number H cyclically and let b_i be the number of inputs from H sent
to i by v, minus one. This is a nonzero integer vector with sum zero.
For any nonempty proper target S in H the gains

    sum_i b_i 1_S(i+j),    0 <= j < k,

sum to zero and cannot all vanish. Indeed at a primitive k-th root
neither polynomial with coefficients b nor that with coefficients
1_S can vanish: each has degree at most k-1 and is nonconstant as
a coefficient list, while the minimal polynomial has all coefficients
one. The Fourier coefficient of the correlation is the product of
the two evaluations with opposite signs of the frequency. Hence
one gain is positive. This is the prime-cycle argument of
[Pin, cited in Steinberg, reference 2](https://arxiv.org/abs/0910.0410).

Starting with a singleton in H, prepend v followed by the appropriate
power of c at each inverse step, computing preimages within H.
Both maps preserve H, and k-1 steps suffice. Prepending the initial
return of Q proves (1). Replacing C(k-1) by (k-1)m leaves a margin
below (n-1)^2 equal to

    (m^2-(2A+1)m-2A)/2,   A=(k-1)(k-2),

which is positive when m>=2A+2.

## Composite cycles and an example separating the return hypotheses

For composite k the same proof works whenever the chosen return v
has b nonzero at every nontrivial k-th root. A collision alone does
not guarantee this: on four points the list of images (0,0,2,2)
gives zero gain for every rotation of the target {0,1}.

One sufficient condition at any k is a word u sending exactly one
member of H outside and the other k-1 bijectively to H minus one
point z. Route the outsider to z+1 in at most m steps. This gives
b equal to the point difference at z+1 and z, and yields the bound

    C(m) + (k-1)(|u|+m+k-1).

For a concrete family take any k>=2 and m>=k+1. Let c fix outsiders.
Use one hub and m-1 other outsiders called traps numbered from zero.
Letter B_i for 0<=i<k sends traps numbered i modulo k to the hub,
sends the hub to i and fixes everything else. A final letter a cycles
0, the traps in order, and the hub, fixing all other points.
The automaton is strongly connected. Every return subalphabet fixing
H pointwise and taking each outsider to H must include every B_i:
trap i cannot otherwise move. A preserved retraction would then have
to label the hub by every i at once. Thus the old fixed-label
hypothesis fails on this H even allowing a choice of return letters.

Here a B_0 B_1 takes 0 to 1 and fixes the remaining core points.
The bound C(m)+(k-1)(k+2) is within the square: twice the margin
is m^2+(4k-5)m-6(k-1), positive for m>=k+1. This example separates
the tests on the specified core, without a priority claim about
reset lengths for the family.

## Verification and limits

Run [the checker](check-flexible-core.py) under Python 3.10+.
It takes a cycle fixing outsiders, return letters moving all outsiders
down a chain with a selectable exit, and enumerates every extra letter.
It keeps the choices splitting H and checks shortest splits, singular
returns, all nontrivial core masks and shortest resets by BFS.

| k | m | splitting choices | maximum split length | maximum reset length |
|---|---|---|---|---|
| 2 | 2 | 160 | 2 | 5 |
| 3 | 2 | 2400 | 2 | 9 |
| 5 | 1 | 27900 | 1 | 14 |

It also tests the arithmetic threshold through k=300 and 90 trap
parameters including composite k. This is finite regression testing,
not proof-assistant verification. In particular general automata need
not supply a cycle with the specified access to its points.
