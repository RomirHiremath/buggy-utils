from buggy_utils import slugify, truncate, mean, median, parse_csv_row


# --- Issue #1: slugify() ---------------------------------------------------

def test_slugify_lowercases_and_strips_punctuation():
    assert slugify("Hello, World!") == "hello-world"


def test_slugify_collapses_repeated_and_edge_hyphens():
    assert slugify("  Multiple   Spaces  ") == "multiple-spaces"


def test_slugify_handles_already_clean_input():
    assert slugify("already-clean") == "already-clean"


# --- Issue #2: truncate() ---------------------------------------------------

def test_truncate_result_never_exceeds_max_length():
    result = truncate("This is a long sentence", 10)
    assert len(result) == 10
    assert result == "This is..."


def test_truncate_no_op_when_already_short_enough():
    assert truncate("short", 10) == "short"


def test_truncate_custom_suffix():
    result = truncate("This is a long sentence", 10, suffix="~")
    assert len(result) == 10
    assert result.endswith("~")


# --- Issue #3: median() -----------------------------------------------------

def test_median_odd_length():
    assert median([3, 1, 2]) == 2


def test_median_even_length_averages_middle_two():
    assert median([1, 2, 3, 4]) == 2.5


def test_mean_still_works():
    # Not a planted bug -- sanity check that mean() is untouched by any fix.
    assert mean([1, 2, 3, 4]) == 2.5


# --- Issue #4: parse_csv_row() ----------------------------------------------

def test_parse_csv_row_strips_whitespace():
    assert parse_csv_row("apple, banana ,  cherry") == ["apple", "banana", "cherry"]


def test_parse_csv_row_single_field():
    assert parse_csv_row("solo") == ["solo"]
