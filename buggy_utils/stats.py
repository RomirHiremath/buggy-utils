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
    return (ordered[mid - 1] + ordered[mid]) / 2
