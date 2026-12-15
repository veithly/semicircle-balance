"""Maximum balanced subsets of sparse even integer circles (Python 3.10+)."""

from bisect import bisect_left, bisect_right
from collections.abc import Iterable, Sequence


def _materialize(period: int, sites: Iterable[int]) -> tuple[int, set[int]]:
    if type(period) is not int or period <= 0 or period % 2:
        raise ValueError("period must be a positive even integer")
    points = set()
    for p in sites:
        if type(p) is not int or not 0 <= p < period:
            raise ValueError("sites must be integer positions in [0, period)")
        points.add(p)
    return period // 2, points


def _path(entries: Sequence[tuple[int, int]]) -> list[int]:
    """Take endpoints of a maximum matching among ordinary adjacent edges."""
    marker = 0
    result = []
    while marker < len(entries) - 1:
        i, p = entries[marker]
        j, q = entries[marker + 1]
        if j == i + 1 and (p == i) != (q == j):
            result.extend([p, q])
            marker += 2
        else:
            marker += 1
    return result


def maximum_balanced(period: int, sites: Iterable[int]) -> tuple[int, ...]:
    """Return a largest distinct subset with every integer-cut imbalance <= 1.

    The two open semicircles exclude both end points. Input order is ignored,
    as are duplicate sites. The answer is sorted; ties are deterministic.
    """
    half, pool = _materialize(period, sites)
    pairs, singles = [], []
    for p in pool:
        if (p + half) % period in pool:
            pairs.append(p)
        else:
            singles.append((p % half, p))
    singles.sort()
    odd = []
    for i, p in singles:
        if not odd or (p == i) != (odd[-1] < half):
            odd.append(p)
    if odd and len(odd) % 2 == 0:
        odd.pop()
    even = _path(singles)
    if len(singles) >= 2:
        i, p = singles[0]
        j, q = singles[-1]
        if i == 0 and j == half - 1 and (p == i) == (q == j):
            wrap = [p, q] + _path(singles[1:-1])
            if len(wrap) > len(even):
                even = wrap
    return tuple(sorted(pairs + max((odd, even), key=len)))


def worst_cut(period: int, sites: Iterable[int]) -> tuple[int, int]:
    """Return (maximum absolute imbalance, first integer cut attaining it)."""
    half, pool = _materialize(period, sites)
    points = sorted(pool)
    extended = points + [p + period for p in points]
    # At all other cuts the value equals the preceding cut's value.
    cuts = {0}
    for p in pool:
        i = p % half
        cuts.add(i)
        if i + 1 < half:
            cuts.add(i + 1)
    best, witness = -1, 0
    for x in sorted(cuts):
        left = bisect_left(extended, x + half) - bisect_right(extended, x)
        right = bisect_left(extended, x + period) - bisect_right(extended, x + half)
        value = abs(left - right)
        if value > best:
            best, witness = value, x
    return best, witness
