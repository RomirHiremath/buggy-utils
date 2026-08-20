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
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s-]', '', text)
    text = re.sub(r'[\s-]+', '-', text)
    text = text.strip('-')
    return text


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
    return text[:max_length - len(suffix)] + suffix
