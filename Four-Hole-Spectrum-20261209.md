# Four-hole image spectrum in an antipodal-collapse binary family

The machine acts on the cyclic group of order 2h. Its first letter is
a rotation by 1; its second sends h to 0 while swapping u and v and
fixing the other states. Assume 0 < u < v and h > 3v. A hole is a
missing state in the image of the whole state set. An antipodal pair
of two holes is called a double; the projection modulo h is its lane.

## Classification

A four-hole set is reachable precisely in the following cases:

- Its four holes project to four different lanes.
- It has one double and two singleton lanes, and at least one singleton
  lane is offset −u or −v from the double.
- It has one double and its two singleton lane offsets are one of the
  unordered pairs {−2v, u−2v}, {−2u, v−2u} (if v ≠ 2u), or {−2u, v}
  (if v = 3u).

All offsets are read modulo h. Both physical representatives of each
singleton lane are allowed. A set consisting of two doubles is
unreachable in this range. The criterion is about whole-state images,
not reset words or complete reachability.

## Singular-letter cost

Among reachable four-hole targets, the maximum of the minimum
number of singular letters is 5 when v ≠ 3u and 6 when v = 3u.
Rotations are unrestricted. These are exact symbolic bounds, not
estimates based on finite enumeration.

## Proof and replay

The necessity argument normalizes any word to cyclically conjugated
copies of the singular letter. A guard-free double persists one step
backward. At a singleton center the predecessor keeps its projection
and its companion can move only from one specified swap lane to the
other; at a double center no rank is lost and the inverse is simply the
swap. The explicit signed-offset comparisons close the list under
these transitions. Separate constructions establish sufficiency and
account for physical orientations. All the non-input conditions are
proved from the actual letter actions.

Main Lean endpoints: `defect_four_full_shape` and
`defect_four_worst_singular_cost`. Source replay used Lean 4.33.1 and
the pinned Mathlib revision in the package manifest. The independent
source replay and kernel checks are included in the package.

For context, [Casas–Volkov](https://arxiv.org/abs/2311.00077) bound
ordinary reaching lengths for completely reachable binary automata.
[Wang–Dong](https://arxiv.org/abs/2610.39833) study words that avoid or
compress from an already reached image. Neither studies this same
cost and target-layer classification. This does not assert global
priority or settle the Černý conjecture.
