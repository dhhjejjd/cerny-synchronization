# A single merge restricts block sizes

Consider a strongly connected complete automaton on n >= 2 states with
a singular letter. Take a partition P of its states into b < n blocks
such that every letter preserves the size of the inverse image of
each block. Suppose every target cutting a block (meeting it without
containing it) strictly expands by inverse image within d letters.

Form P_1=P. To get P_(i+1), coarsen P_i minimally so the image of
each P_i block under each letter lies in a single new block.
Assume this process reaches one block. This last test is automatic
on synchronizing inputs, as shown below.

**Theorem.** Put

    R(n,b) = sum of n - min(2^u,(u+1)^2)
             over even u with 2 <= u <= b and (u+1)^2 <= n.

Then the automaton synchronizes and its reset threshold is at most

    1 + (n-2)(d+b-1) - R(n,b).

Thus (n-2)(d+b-1-n) <= R(n,b) suffices for the Cerny bound.
For b=n-1 the saving is n^(3/2)/3 + O(n), by summing the odd
squares through sqrt(n) (the exponential minimum changes only
constantly many terms). This permits d of order sqrt(n) even with
just one initial identification.

For letters of rank at least n-1 take the connected components of
the undirected edges joining the missing and doubled points of
singular letters. A target cuts a component exactly when some
letter changes its inverse size. The partition hypothesis holds
since each imbalance cancels inside one component. More generally
one may start with the components of any graph whose edges certify
expansion in both directions for separating targets, provided each
component passes the inverse size test. There is no rank restriction
in the theorem.

## The single-merge lemma

Suppose P_i has u blocks and P_(i+1) has u-1. Write a,b' for the
sizes of the two merged blocks and c=a+b'. Then **every old block
has size in {a,b',c}**.

Indeed, fix a letter. The inverse images of the new blocks form a
partition into u-1 nonempty unions of old blocks: a new block is a
union of initial blocks, so its inverse image has the same size.
Exactly two old blocks are grouped, the others pass singly.
The multiset of new sizes determines the unordered pair of grouped
sizes uniquely. In the difference of new and old multiplicities
the only positive entry is at the sum, strictly larger than either
summand, and the negative entries specify both summands with
multiplicity. Thus this letter also groups sizes a,b'.

If any other size s occurs, the union of all old blocks of size s
is unchanged as a set by the partition merge. Under every letter
each such block goes into a new block of size s, since it passes
singly. This gives a nonempty proper forward invariant set,
contrary to strong connectivity. This proves the lemma.

Consequently every union size is A a + B b' for integers A,B in
[0,u], counting a block of size c once in each coefficient.
There are at most min(2^u,(u+1)^2) sizes including 0 and n.

## Paying for the levels

Let U_i be the family of unions at level i. By construction U_(i+1)
consists of members of U_i whose inverse images by all letters are
in U_i. Equivalently a set belongs to U_i exactly when all pullbacks
through length i-1, including itself, belong to U_1. This follows by
induction. If the partition ever stabilizes with multiple blocks,
a proper nonempty block then retains its size under all inverse
words, ruling out synchronization. Hence on the assumed chain each
block count above one occurs at most once.

A proper nonempty S belongs to an initial segment of t families,
possibly none. A shortest pullback leaving U_1 costs t and preserves
size at every step, since the target before each step belongs to U_1.
It now cuts a block, giving expansion in at most t+d. Start with
a one-letter inverse collision at a singleton and repeatedly grow.
Each size from 2 through n-1 is visited at most once. Charge d for
each and, for each level above one block, charge the number of
distinct union sizes in this range. This is the size accounting of
[the binary filtration](binary-filtration.md).

Allow n-2 units for every possible block count 2 through b.
For each even u in the sum, if u is skipped, its full allowance is
saved. If visited and followed by u-1, the lemma saves at least
n-min(2^u,(u+1)^2), after discarding 0 and n. Otherwise u-1 is
skipped and pays the saving. At u=2 only the first two cases are
possible. These charges are disjoint since the pairs {u-1,u} are
disjoint. This proves the bound.

## A comparison on a binary family

Use the [earlier family](binary-filtration.md) with a shorter tail:
take m >= 20, n=36m^2. On states 0 through n-1 let g cycle the
first 2m in order, fixing the others. Let f cycle 0,2m,...,n-1,
send m to 0 and fix the remaining states. The two cycles share 0,
giving strong connectivity. Only 0 and m are initially identified.
The imbalance of f is e_0-e_m, reversed by f followed by g^m,
so d=m+1 works. It is exact since pulling back the singleton m
before reaching 0 can only move backwards by g, stay put or die
under f. Reaching 0 takes at least m steps, then expansion costs one.

The eventual equivalence is closed under both letters. Applying f
to the initial pair joins 2m to 0, then g joins the first cycle to
2m and successive applications of f join the tail. Hence b=n-1
and the chain terminates. The first 2m even indices through 4m
each save at least n/2 since (4m+1)^2 <= n. This exceeds the
required (m-1)(n-2) in total. The earlier uniform binary count
saves at most n log2(n), too little since log2(36m^2) < m-2
at 20 and its derivative is less than one thereafter.
For m=20 the old saving, required saving and new saving are
156420, 273562 and 561635. This compares two estimates only.

## Context and checks

For background see Steinberg's [averaging method](https://arxiv.org/abs/0910.0410)
and Bondar and Volkov's [defect-one graph](https://arxiv.org/abs/1607.00554).
Here the initial graph in the rank-restricted application uses
letters alone and forgets orientations. The extra input is the
single-merge restriction on sizes. No priority claim is intended.

Run [the Python checker](check-merge-sizes.py) with Python 3.10+
and assertions enabled. In degrees 2,3,4 it tests all 3,120,9324
unordered distinct strongly connected synchronizing letter pairs,
respectively, and all 3,192,24132 admissible initial partitions
across those pairs, respectively. It computes exact inverse distances,
checks the single-merge lemma and compares the charges with reset
lengths. Family parameter checks cover m=20 through 50 without
subset enumeration. There is no proof-assistant verification.
A short expansion bound for cutting targets is still an assumption.
The argument does not establish the general conjecture.
