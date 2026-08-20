"""Lightweight CSV-row parsing (no quoted-field support, by design --
that's out of scope; this just needs to correctly split and clean up
simple comma-separated fields)."""


def parse_csv_row(row: str) -> list[str]:
    """
    Split a simple CSV row into cleaned fields: split on commas, and
    strip leading/trailing whitespace from each field.

    Example:
        parse_csv_row("apple, banana ,  cherry") -> ["apple", "banana", "cherry"]
    """
    # BUG: splits correctly but doesn't strip whitespace from each field,
    # so parse_csv_row("apple, banana") currently returns
    # ["apple", " banana"] instead of ["apple", "banana"].
    return row.split(",")
