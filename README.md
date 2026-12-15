# Semicircle balance

Choose a largest subset of sites on an **even integer circle** so that every
diameter with integer endpoints splits the selected sites as evenly as
possible. Both open sides must differ in size by at most one; points on the
diameter are ignored. This is a discrete problem: sliding the diameter by real,
non-integer offsets would impose a different constraint.

Python 3.10+, standard library only. Copy `semicircle.py` into your project.

```pycon
>>> from semicircle import maximum_balanced, worst_cut
>>> ring = [0, 3, 6, 9, 12, 18]
>>> worst_cut(24, ring)
(2, 0)
>>> keep = maximum_balanced(24, ring)
>>> keep
(0, 3, 6, 12, 18)
>>> worst_cut(24, keep)
(1, 0)
>>> maximum_balanced(20, [0, 9])  # the wrap edge matters
(0, 9)

```

Input positions lie in `[0, period)`. Repeated positions count once. The
returned subset is a sorted tuple. `worst_cut` independently finds the largest
absolute difference and the first cut where it occurs, using binary searches
at event positions and their successors. Both routines take O(s log s) time
and O(s) memory for s distinct positions, plus linear input processing; they
do not allocate an array proportional to the circumference.

## Why this finds an optimum

Write the period as 2h. Fold the circle at h, recording +1 for a chosen lower
site and −1 for a chosen upper site; antipodes cancel. Call these net charges
s[i], extended by s[i+h] = −s[i]. Let D[i] be the signed cut difference,
clockwise side first. Then

    A[i] = D[i] + s[i]
    A[i+1] = A[i] - 2*s[i]
    A[i+h] = -A[i].

The parity of A is the parity of the subset size.

- **Odd size.** At every singleton, A is the sign of that singleton. At a gap
  A is unchanged. Thus singletons alternate in folded order and their count is
  odd. This is also sufficient, by the recurrence. Take one per sign run and
  trim one if necessary.
- **Even size.** A is zero at a gap. At a singleton of sign s it is either
  zero (starting a pair) or 2s (ending a pair). Each start forces an adjacent
  end of opposite sign, and conversely. Crossing the fold's seam reverses the
  sign, so the endpoints there must have the *same* ordinary sign. Each such
  matching gives a feasible selection by setting A to zero except at ends.
  The recurrence with the sign-reversing boundary has a unique solution.
  Compare the best path matchings with and without the seam edge. Greedily
  taking the first possible edge is optimal on a path by exchanging the edge
  at the first matched vertex.
- **Available antipodal pairs may all be taken.** If only one endpoint of an
  available pair is selected, remove the singleton together with a neighbor
  in the alternating subsequence (odd case) or its match (even case). The
  singleton-only case may simply be removed. These operations preserve
  feasibility and cost at most two positions, regained by adding the two
  antipodes. Repeat until no pair is split.

Run `python -m unittest -v` and `python -m doctest README.md`. Tests include a
direct cut oracle and optimal-cardinality comparison over all 5,460 site
pools on even periods through 12, plus random cases and huge sparse indices.
