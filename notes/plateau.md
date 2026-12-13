# Flat delays and a bound by the sign of the first change

Use the [extra wait notation](delay.md) for a complete automaton on
n>=3 states. For a nonempty proper target S let j(S) be the shortest
length changing its inverse size, and E(S) the shortest increasing
it. Assume every j is finite. This holds on strongly connected
synchronizing inputs. Assume the extra wait E-1 at depth one is
at most d, a nonnegative integer. No permutation or rank hypothesis
is made. The previous propagation lemma gives E<=j+d everywhere.

We give a size test tolerating linear d and a family showing that
the worst extra wait need never decrease, even through a long
interval at one fixed size.

## Counting only the sizes that need the extra wait

Call a target delayed if E>j: all shortest changes are losses.
For size k write M_k for the maximum j and Z_k for the maximum j
among delayed targets, using zero for an empty latter class.
Let B_i be the sizes of delayed targets at depth exactly i.

    B_i = { k : Z_k >= i }.

Indeed pulling a target of depth j>1 back by the last letter of
a shortest change preserves its size and gives depth j-1. An
expansion there in j-1 would give one here in j. Thus delayed
targets propagate back to each smaller depth at the same size.
One may test delay at depth i just by requiring all gains through
i to be nonpositive and at least one strictly negative, with all
gains through i-1 zero. No longer expansion search is necessary.

The reset threshold is at most

    1 + sum over k=2,...,n-1 of max(M_k, Z_k+d),                (1)

where the second argument may be dropped when Z_k=0. Start with
a one-letter inverse collision, available since some first change
exists. Then grow until full. Each size occurs at most once, and
only a delayed target requires the second argument.

**Theorem.** The square follows if d<=(sqrt(2)-1)n and

* M_k <= max(k,n-k) for every size k;
* for each i>(n-d)/2, either every k in B_i satisfies k>=i,
  or every k in B_i satisfies k<=n-i.

The choice of side can change at each depth. More precisely (1)
is bounded by

    1 + sum over k=2,...,n-1 of max(n-k,k+d).                 (2)

**Proof.** Compare the sums one horizontal level t>=1 at a time.
The baseline max(k,n-k) already covers k>=t or k<=n-t in (2).
To exceed the baseline at level t, the left side needs Z_k>=t-d.
Put i=t-d. If i<=(n-d)/2 then i<=n-t, so every remaining k
already satisfies k+d>=t. Otherwise the delayed sizes are confined
to one side by the second hypothesis and nesting. In the remaining
interval n-t<k<t, at most as many sizes are covered by k<=n-i
as by k>=i: reflect k to n-k. The domain omits size one but keeps
n-1, so this comparison still holds (if i=1 the sides coincide).
This proves (2).

For d<=1 every term in (2) is at most n. Otherwise put
F(x)=max(n-x,x+d). Convexity on each unit interval gives

    sum_{k=2}^{n-1} F(k)
      <= integral_0^n F(x) dx - (F(0)+F(n))/2 - F(1)
      <= (3n^2+2nd+d^2)/4 - 2n - d/2 + 1
      <= n(n-2).

Here the integral is at most n^2 precisely for the indicated
range of nonnegative d. Adding one gives (n-1)^2.

### A way to check the side condition

Let H_i span imbalances through length i. If H_(i-1) contains all
point differences on a set C of at least i states, each depth-i
mask is constant on C. Having such a C at each occupied i>n/2
implies the first hypothesis. For the second, at each required i
suppose such a C exists and every length-i imbalance modulo H_(i-1)
is a nonnegative combination of differences e_y-e_x with x in C,
or all admit the reverse orientation. In the former case a strict
loss requires C inside the mask, and in the latter it requires C
outside. These sufficient conditions do not require computing E.

## No uniform decay, even with size fixed

Take the [earlier two-letter construction](binary-filtration.md)
with m>=2 and n>=3m. The permutation g cycles 0,...,2m-1 in order,
fixing the tail 2m,...,n-1. The letter f cycles 0,2m,...,n-1 in
order, sends m to 0 and fixes the other points. The common state
0 gives strong connectivity. Put h=e_0-e_m, the imbalance of f.
Appending g^m reverses h, so d=m suffices.

For every 1<=r<=n-2m and every 1<=i<=n-2m-r+2 there is a target
of size n-r with

    j=i,    E=i+m.                                              (3)

For i>=2 omit the r consecutive tail points beginning at
a=2m+i-2. For i=1 omit 0 and the first r-1 tail points. Track
these omitted points under inverse letters. Each must travel
backwards at least i-1 steps to reach 0, and the first one does
so under i-1 inverse copies of f. Before this the size cannot
change. One more inverse f at this stage increases the omitted
size since 0 is present and m absent. This proves j=i.

To shrink the omissions, track one distinct predecessor per original
omitted point. For f use the inverse of its permutation cycle and
fixed points on the complement of {m}, choosing n-1 at 0. This
partial inverse is injective and fails only at m. For g use its
inverse permutation. Starting in the tail or at 0, reaching m by
these choices first requires reaching 0 and then at least m more
steps: only inverse g advances from 0 backwards along the first
cycle toward m, and inverse f at 0 returns to the tail. Thus the
r selected points survive through i-1+m steps. Conversely after
the first i-1 inverse f steps use m inverse g steps to replace 0
by m while fixing the remaining tail points. One more inverse f
loses m, proving (3).

### Exact last depth and a size bound

The recursion H_(s+1)=H_1+sum_a a_* H_s uses pushforward over
letter fibres. The g translates of h give all antipodal differences
by length m. Pushing h through f gives e_(2m)-e_0 at length two.
Its first m placements under g connect the tail head to one point
of every antipodal pair by length m+1. Successive f pushforwards
also connect the tail in order. Thus for i>=m+2 through n-2m+1,
H_(i-1) contains all differences on

    C_i = [0,2m+i-3].

At length n-2m+1 the entire space of zero sums is reached, including
when n=3m. Hence (3) for r=1 realizes the maximum extra wait m
at every occupied depth. Choosing n=4m and r=m keeps the same
size 3m through m+2 depths.

A depth-i target with i>=m+2 is constant on C_i. If it omits C_i,
it must contain the next point 2m+i-2: all imbalances through i
are supported on C_i plus that point by the same recursion (g
stays on the first cycle and f advances the tail by one). Pulling
back through f^i then expands it, by the first-arrival calculation
above. So a delayed target here contains C_i. This gives the
following bound directly, including shallow depths:

    E(S) <= max(2m+1, n-k-2m+2, k-m+2),    k=|S|.

The shallow term uses i<=m+1. The other two terms use respectively
omission and inclusion of C_i. All three are at most n. Thus the
family synchronizes within the square even with completely flat
maximum delays. At n=15,m=3 summing this bound after one collision
gives 116, compared with 170 from charging the worst depth and
delay uniformly. The exact reset threshold there is 39.

## Verification and limitations

Run [the Python checker](check-plateau.py) with assertions enabled.
It checks nesting and (1) by exact inverse search for all unordered
distinct strongly connected synchronizing letter pairs through
degree four starting at two. It checks 669 instances of (3) through
degree 15, 1190 abstract orientation patterns through degree 12 and
the arithmetic of (2) through degree 1000. These are finite tests
with no proof-assistant formalization. The family rules out forced
decay of the maximum extra wait. The two size restrictions and
the bound on d remain hypotheses in the general theorem.
