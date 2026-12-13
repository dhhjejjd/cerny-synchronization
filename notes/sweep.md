# A repeated word compensates for the long pair segment

For every odd m >= 3 the [two-cycle family](stretch.md) on n=3m
states has reset threshold at most

    2m^2 + 11m - 3 < (3m-1)^2.

The earlier lower bound forces at least n+2 visits at size two
on the inverse path. Here we pay for all sizes together, using a
forward word with a repeated middle block. For m>=9 the block
has length 2m+2, contains just six occurrences of b and is used
m-5 times. The bound is constructive and need not be sharp.

## A sufficient condition for arbitrary complete automata

Use reading order. Let K be nonempty and let D_1,...,D_h be
sets of states. Suppose words P,W,S satisfy

    Q P is contained in K union D_1 union ... union D_h,
    (K union D_1) W is contained in K,
    D_j W is contained in K union D_1 union ... union D_(j-1)
        for 2 <= j <= h,
    K S is a singleton.

Then P W^h S resets. Each application of W lowers the largest
possible outside index by at least one. This argument does not
charge by current image size. For fixed P,W,K with K W contained
in K, the least required number of repetitions to enter K is
the maximum first hitting time of K under W from Q P, possibly
infinite. The sets of equal positive hitting time give the layers.

## The words

There are states X_i modulo m and Y_j modulo 2m. Letter a subtracts
one on both cycles. Letter b has the same action except for

    X_0,Y_0 -> Y_1,    X_2 -> Y_(m-1),
    Y_2 -> X_(m-1),    Y_m -> Y_(2m-1).

For m>=9 specify each word separately by the zero-based positions
of b. Fill every other position with a, including trailing positions.

| Word | Length | Positions |
|---|---|---|
| P | 8m | 2, 6, m+2, m+6, 3m, 3m+4, 4m+6, 5m, 5m+6, 6m+2 |
| W | 2m+2 | 2, 8, m, m+2, m+4, m+8 |
| S | 11m+7 | 2, 4, m+2, m+4, m+6, 3m+2, 3m+6, 4m+2, 4m+4, 5m, 5m+6, 6m+2, 7m+6, 8m+2, 8m+4, 9m+6, 11m+6 |

## Checking the action on six columns

Column i consists of X_(2i), Y_(2i), Y_(2i+m), numbered locally
3i,3i+1,3i+2. The m columns indexed from 0 partition the states
because m is odd. Put

    K = {0,2,3,4,5,8,9,11,14},     D_j = column 4+j
    for j=1,...,m-5.

Work in a rotating frame within each word. After t letters add t
to physical indices within their cycles. Letter a now fixes every
site. At position t congruent to 2i+(p-1)m modulo 2m, p=1 or 2,
the action of b in the frame is the following operation G(i,p)
for the column indices used below. Let

    x=3i, y=3i+p, z=3i+3-p, u=3i+3, v=3i+3+p.

Then x,y go to v, z goes to y, u goes to z and v goes to x.
All other sites stay put. For example the two inputs X_0,Y_0
at physical time t have frame labels X_t,Y_t and both land at
Y_(t+2). The three other exceptional inputs give the remaining
assignments. None of the operations below crosses the last column.

For a short finite check write ip for G(i,p). Applying the listed
operations from left to right gives the following frame images.

| Word | Operations | Input | Output |
|---|---|---|---|
| P | 11 31 12 32 02 22 31 02 32 11 | 0 through 14 | K |
| W | 11 41 02 12 22 42 | K union column 5 | contained in K+3 |
| S | 11 21 12 22 32 12 32 11 21 02 32 11 32 11 21 32 32 | K | {14} |

Here K+3 adds three to each local site number. These checks involve
at most 18 sites and are independent of m. To return to physical
indices subtract the word length. P needs no correction and leaves
later columns intact. For W the correction subtracts two on both
cycles, so K+3 becomes K. All columns from 6 onward were untouched
in the frame and move back by one column in physical coordinates.
For S the correction preserves the singleton. This verifies the
sufficient condition. The total length is

    8m + (m-5)(2m+2) + 11m+7 = 2m^2 + 11m - 3.

## Small parameters and reproducibility

For m=3,5,7 use the explicit lists of b positions in
[check-sweep.py](check-sweep.py), ending with the final b. Direct
replay gives the following finite certificates.

| m | n | Length | Final state |
|---|---|---|---|
| 3 | 9 | 37 | Y_1 |
| 5 | 15 | 77 | Y_1 |
| 7 | 21 | 129 | Y_1 |

All three lengths satisfy the bound. The difference from the square
of n-1 to the polynomial upper bound is 7m^2-17m+4, positive for
m>=3. The [previous computation](stretch.md) established optimality
of the first two small lengths. We claim no optimality for 129.

Run the checker with Python 3.10+ beside [check-stretch.py](check-stretch.py).
It checks the three finite frame calculations, then independently
replays the words on the forward automaton for odd m from 3 through
201. It uses individual letters through m=25 and skips runs of a
by modular subtraction thereafter. The general proof uses the
column calculation, not extrapolation. No proof assistant was used.
Finding words and layers with a comparable total budget in general
remains open.
