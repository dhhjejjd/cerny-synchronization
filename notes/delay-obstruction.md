# A unique shortest reset with nine deficient cuts

**Theorem.** For every positive integer k there is a strongly connected
complete binary automaton with 88k−12 states and a unique shortest reset
of length 69k. Nine internal cut spaces of this word span dimension
eight over the rationals. There is also a five-letter example with
20 states and reset threshold 17.

This answers [question (2)](shortest-cuts.md) negatively even when
the shortest word may be chosen freely. By the earlier
[eight-cut theorem](eight-cuts.md), nine is the least possible size of
a deficient selection on a shortest word. We make no minimality claim
about the state count. The examples satisfy the Černý bound with room
to spare.

## A weighted four-state calculation

On 0,1,2,3 take the following maps, with images in state order.
Read words left to right.

    letter    images    cost I    cost II
      a        0231        2          7
      b        0132        1          5
      c        0223        1          5
      d        2300        5         18

For both costs the unique cheapest reset is W = cabcbadabc.
Here is a short certificate. The minimum remaining cost D is zero
on singletons and has the following values elsewhere.

    subset  01  02  03  12  13  23  012  013  023  123  0123
    I        9  12  11   1   2   4   13   14   16    5    17
    II      35  47  42   5  10  17   52   57   64   22    69

For each nonsingleton S, substitution gives
D(S) = min over z of cost(z) + D(z(S)). Thus every reset costs
at least D by telescoping, and a minimizing step strictly decreases D.
Starting at 0123, the successive minimizing letters are uniquely
c,a,b,c,b,a,d,a,b,c in each row. The base graph is strongly connected
since a cycles 1,2,3 and d interchanges 0 and 2.

## Two unweighted realizations

Both machines have states (x,p) with datum x and phase p. Each encoded
letter z acts from **every** phase by (x,p) ↦ (z(x),empty).
This property will control suffix fibres as well as prefix images.

**Timer.** For cost I take phases 0 through 4 with empty phase 0.
The fifth letter t increases the phase by one, capped at 4. A command z
returns to phase 0, applying z to the datum if p+1 ≥ cost(z) and
leaving the datum unchanged otherwise. Encode z by cost(z)−1 ticks
followed by z. This gives the stated action from every phase.

Starting with the four states of phase 0, all phases stay equal.
The paid commands in any reset must reset the base and their total
cost is at most the input length. Equality precludes unpaid commands,
extra ticks and trailing ticks. Hence encoding W gives the unique
shortest reset of all 20 states. From any state one command reaches
phase 0, encoded words then reach any datum there, and ticks select
any phase.

**Binary decoder.** For cost II start with the code

    a   0011011
    b   00101
    c   00111
    d   0011010 followed by eleven ones

Replace each bit by k copies of itself. The resulting code is prefix
free. Each word begins with a marker of 2k zeros, contains no other
occurrence of that marker and ends in one. No nonempty proper suffix
of a word is a prefix of a codeword. Indeed a short prefix through
length 2k ends in zero and a longer prefix starts with the marker.

The phases are all distinct proper code prefixes including the empty
string. The original trie has 19 proper prefixes and four leaves.
Subdividing its 22 edges into k edges each gives 22k+1 vertices,
of which 22k−3 are phases. For input bit r in phase p, apply z to
the datum if pr equals its codeword, otherwise leave the datum alone.
The new phase is the longest suffix of pr that is a proper code prefix.

From empty phase this tracks the longest such suffix of the input
by induction. Any nonempty candidate before removing the last bit
has its preceding part among suffixes of the previous phase.
A completed codeword is detected in full because its prefix missing
the last bit cannot be a proper suffix of a longer proper prefix
(the marker would occur internally). Code occurrences cannot nest
or overlap by the marker and prefix properties.

From an arbitrary phase, reading the marker cannot complete a
codeword and leaves exactly the marker as phase, since no longer
proper prefix ends with the marker. Thus a complete encoded letter
has the asserted action from every phase. Strong connectivity follows
by reading one codeword, reaching any datum by encoded letters, then
reading the desired proper prefix.

On the four empty-phase states every reset must contain a sequence
of detected codewords resetting the base. Their disjoint lengths
sum to at least 69k by cost II. Equality requires that they cover
the input and encode W. Conversely that encoding resets every state.

## The common obstruction

Select the boundaries after commands 1 through 9 of W. Write X_j for
all states of datum j. Prefix images S use only empty-phase states.
An exterior block is a fibre of the remaining suffix disjoint from S.
In the last column digits together denote a union of the corresponding
X_j, and commas separate blocks. The binary positions are divided by k.

    command   timer position   binary position/k   S     exterior
       1            1                  5          023       1
       2            3                 12          013       2
       3            4                 17          012       3
       4            5                 22           02      13
       5            6                 27           03      12
       6            8                 34           01      23
       7           13                 52           23       0,1
       8           15                 59           13       0,2
       9           16                 64           12       0,3

The table follows by applying the four maps to each prefix and suffix,
since every selected suffix begins with a full encoded letter.
Use the [faithful lift](forest-cuts.md) of the cut space
A_i = im P_i ⊗ row T_i on the sum-zero hyperplane. It is spanned by
(e_x−e_y) times the indicator row of an exterior block, for x,y in S.
These matrices have zero diagonal. If a sum annihilates the sum-zero
hyperplane its columns coincide, so the zero diagonal forces it to vanish.

Only four output rows occur and columns coincide within each X_j.
Keeping the four empty-phase rows and columns therefore preserves
dimension. The resulting four-by-four matrices have zero diagonal
and zero column sums, giving at most two dimensions per column.
Cuts 1,2,3 fill columns 1,2,3 respectively. Cuts 7 and 8 give the
independent differences on pairs 23 and 13 in column 0. Hence the
dimension is exactly eight. By the [Rado criterion](shortest-cuts.md)
no simultaneous independent representatives exist for the entire word.

Full shortest-word replacement constraints thus allow this obstruction.
The shifted spaces using the suffix one position later are a separate
question. A dimension argument for the general bound could also seek
to compensate local deficiencies using dimensions outside the selected
span. Neither conclusion follows here.

## Verification

Run [the checker](check-delay-obstruction.py) with Python 3.10 or newer
using `python notes/check-delay-obstruction.py`. It verifies both cost tables
and unique minimizing paths. Independently it constructs the full timer
and binary machines for k = 1,2, checks strong connectivity and counts
all shortest paths to singleton subsets by breadth-first search.
There are respectively 74, 295 and 647 reachable subsets. It verifies
the signature and computes exact rational ranks for all 511 nonempty
selections in each example. Only the full nine fail. The argument for
arbitrary k is a paper proof. No proof assistant verification is claimed.
