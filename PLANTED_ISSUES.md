Copy each of these into a real GitHub issue on the toy-repo once it's
pushed (Settings -> keep Issues enabled -> New Issue). The agent reads
issue title + body, so keep them as-is.

---

### Issue 1: `slugify()` doesn't lowercase or strip punctuation

**Title:** slugify() produces incorrect slugs

**Body:**
`slugify("Hello, World!")` currently returns `"Hello,-World!"`. It should
return `"hello-world"` -- lowercase, punctuation stripped, spaces
collapsed into single hyphens, no leading/trailing hyphens.

See `buggy_utils/strings.py`.

---

### Issue 2: `truncate()` result can exceed `max_length`

**Title:** truncate() output is longer than max_length

**Body:**
`truncate("This is a long sentence", 10)` currently returns a 13-character
string (`"This is a lo..."`) even though `max_length=10` was requested.
The suffix should count toward the total length, not be added on top of it.

See `buggy_utils/strings.py`.

---

### Issue 3: `median()` is wrong for even-length lists

**Title:** median() doesn't average the two middle values

**Body:**
`median([1, 2, 3, 4])` currently returns `3`. The correct median of an
even-length list is the average of the two middle values, so this should
return `2.5`.

See `buggy_utils/stats.py`.

---

### Issue 4: `parse_csv_row()` doesn't strip whitespace

**Title:** parse_csv_row() leaves whitespace around fields

**Body:**
`parse_csv_row("apple, banana ,  cherry")` currently returns
`["apple", " banana ", "  cherry"]`. Each field should be stripped of
leading/trailing whitespace, so it should return
`["apple", "banana", "cherry"]`.

See `buggy_utils/parsing.py`.
