"""Basic statistics helpers."""


def mean(values: list[float]) -> float:
    """Arithmetic mean of a non-empty list of numbers."""
    if not values:
        raise ValueError("mean() requires at least one value")
    return sum(values) / len(values)


def median(values: list[float]) -> float:
    """
    Median of a non-empty list of numbers. For an even-length list, this
    is the average of the two middle values (standard definition).

    Example:
        median([1, 2, 3]) -> 2
        median([1, 2, 3, 4]) -> 2.5
    """
    if not values:
        raise ValueError("median() requires at least one value")
    ordered = sorted(values)
    mid = len(ordered) // 2
    if len(ordered) % 2 == 1:
        return ordered[mid]
    # BUG: for even-length lists this should average ordered[mid-1] and
    # ordered[mid], but it just returns ordered[mid] (the upper middle
    # value), which is off by an amount that depends on the data. E.g.
    # median([1, 2, 3, 4]) currently returns 3 instead of 2.5.
    return ordered[mid]
