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
    return [field.strip() for field in row.split(",")]
