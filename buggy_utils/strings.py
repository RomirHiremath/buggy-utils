"""String utilities."""
import re


def slugify(text: str) -> str:
    """
    Convert text into a URL-friendly slug: lowercase, alphanumeric words
    joined by single hyphens, no leading/trailing/duplicate hyphens.

    Example:
        slugify("Hello, World!") -> "hello-world"
        slugify("  Multiple   Spaces  ") -> "multiple-spaces"
    """
    # BUG: doesn't lowercase, doesn't strip punctuation, doesn't collapse
    # repeated/leading/trailing hyphens. slugify("Hello, World!") currently
    # returns "Hello,-World!" instead of "hello-world".
    return text.replace(" ", "-")


def truncate(text: str, max_length: int, suffix: str = "...") -> str:
    """
    Truncate text to at most max_length characters TOTAL (including the
    suffix), appending suffix only if truncation actually occurred.

    Example:
        truncate("This is a long sentence", 10) -> "This is..."   (len == 10)
        truncate("short", 10) -> "short"    (no truncation needed)
    """
    if len(text) <= max_length:
        return text
    # Reserve room for the suffix so the total length does not exceed max_length.
    return text[:max_length - len(suffix)] + suffix
