# Directed witnesses whose steps generate the cycle together

Use the [directed boundary setting](directed-boundary.md). The
automaton is complete on Z/n and has two reflection letters whose
offsets differ by a unit. Rescale so they differ by one.

Call x → x+r a witness at cost d if every subset containing x+r
and omitting x has a strictly larger inverse image under some word
of length at most d. The word may depend on the subset. For example
an imbalance in the [short word cone](boundary-cone.md) with a single
positive entry at x+r and a negative entry at x suffices.

**Theorem.** Suppose a list of witnesses at cost d has nonzero steps
r_i with gcd(n,r_1,...,r_s)=1. The automaton synchronizes. Its reset
threshold is at most (n−1)² under either condition:

* d=2 and n ≥ 11,
* d ≥ 2 and n ≥ (6d−4)³.

The second assertion is a paper proof. In the first, only n=12,15
use finite computation below. No individual step has to be a unit.

For example, for any multiple of 30 take the two reflections and f
sending 2 and 5 to 3, sending 3 to 0 and fixing everything else.
The imbalance of f² is 3δ_0−δ_2−δ_3−δ_5. The steps −2 and −3
already suffice together, although none of the three steps to 0
is a unit. This illustrates the witness test without a priority claim
for the threshold of this example.

## Savings by size

For a target S write k=|S|. For step r let U and V be the starts
of changes 0 to 1 and 1 to 0, respectively, from i to i+r on its
indicator. They have the same cardinality, possibly zero. At least
one witness has changes on each nonempty proper S, since invariance
under all the steps implies constancy.

As in the [single-edge count](directed-boundary.md), at placement
length at most L−1, rotations offer 2 floor((L−1)/2)+1 consecutive
starts for U and reflections offer 2 floor(L/2) consecutive starts
for V. The starts are the placed tail for rotations and the placed
head for reflections. These counts are L and L−1 in some order.
At L=n the target therefore expands after a placement and a witness
word. This gives synchronization by inverse expansion.

Take L=n−h with 1 ≤ h < n. Let b_h count the sizes 2 through n−1
for which some target has no successful placement at this limit for
any witness. Such a target has U and V confined to fixed intervals
of lengths h and h+1 in some order, for each witness separately.
A one-step inverse collision starts the construction. Charging the
worst placement at each subsequent size, even those skipped, gives

    threshold ≤ (n−1)² + (n−2)(d−1) − sum_h (n−2−b_h).

Indeed the baseline placement costs n−1 per size, and the saving
counts exactly the shorter limits that work for every target of
that size.

## Large order of one step

For any one step put g=gcd(r,n). The identity

    rk ≡ sum_{i in V} i − sum_{i in U} i  (mod n)

follows by summing i times the bit difference. If |U|=|V|=j>0,
lift the two intervals separately to the integers. The possible
differences lie in an interval of width j(2h+1−2j), by comparing
the largest and smallest j-element sums in each interval. Only
multiples of g occur, each giving at most g possible sizes. For
j=0 there are at most g−1 proper sizes. Thus

    b_h ≤ (h+1)g−1 + g sum_{j=1}^h floor(j(2h+1−2j)/g).        (1)

For d=2 we need b_1+b_2 ≤ n−2. Adding (1) gives

    5g−2 + g(floor(1/g)+floor(3/g)+floor(2/g)).

Choose a step of largest additive order M=n/g. Since the lcm of
all step orders is n, M ≥ 5 when n ≥ 11 except possibly n=12:
orders through four have lcm 12. For g ≥ 4 the desired bound
follows at once. For g=1,2,3 the displayed expression is respectively
9,12,16. This leaves only n=12,15 in the stated range.

In either remaining degree, a unit step works by g=1. Otherwise
some two steps generate together since n has only two prime divisors.
The checker below treats all such pairs. The minimum total savings
over all tested positions and steps are 32 for n=12 and 53 for
n=15, exceeding the required 10 and 13.

## Small orders and the cubic size condition

Put t=n^(1/3) ≥ 6d−4. For each h=1,...,3(d−1) we show that at
least (n−2)/3 sizes are saved. Here h+1 ≤ t/2.

If M ≥ t, use (1) with g ≤ t². The sum after multiplying out g
is at most the sum of the first h squares minus h, hence at most
h³. Thus b_h ≤ n/2−1+n/8 ≤ 2(n−2)/3.

If M < t, adjoin the steps one at a time to the subgroup generated
so far, starting at zero and omitting redundant steps. Let m_i be
the index of each old subgroup in the enlarged one. Then
2 ≤ m_i ≤ M and their product is n. Every residue has a unique
expression as a sum of these steps with coefficients chosen from
centred representatives modulo m_i. Indeed one can strip off the
last coset successively. The mean absolute value of coefficient i
for a uniform residue is at most m_i/4. Also sum m_i ≤ 3t, since
x/log x on [2,t] has its maximum at t for t ≥ 4 and
sum log m_i = log n = 3 log t.

For any failing target put Δ(z)=|S symmetric difference (S+z)|/2.
This is subadditive and even. Each generator has Δ(r_i) ≤ h since
the smaller omitted interval has length h. Averaging the centred
expressions over all residues gives

    k(n−k)/n = mean_z Δ(z) ≤ h sum m_i / 4 ≤ 3ht/4.

The equality counts ordered pairs in S. Thus min(k,n−k) ≤ 3ht/2,
so b_h ≤ 3ht ≤ 3t²/2 ≤ 2(n−2)/3 for t ≥ 8. This completes both
cases. Summing over the 3(d−1) limits pays the full excess.

## Reproduction and scope

Run [the standard-library checker](check-generating-steps.py) with
Python 3.10+ and assertions. For n=12,15 it translates the first
tail to zero, varies both directed steps, the second tail and the
first reflection offset (the other is one larger), and enumerates
all masks by integer bitsets. It tests both alternating words at
every positive length through n−2. It also checks sample arithmetic
for (1) and the cubic condition. No proof-assistant formalization
is supplied.

The theorem assumes a generating list at the stated cost. Whether
the available short witnesses suffice for arbitrary synchronizing
automata with the two reflections is not proved here.
