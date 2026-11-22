# A5 — expected answers, written before running (2026-11-22)

**a1**: Line 13, security, high: `name` is user input concatenated straight into the SQL string (SQL injection). Lines 14–15, edge_case, high: when no user matches, `row` is None and `row[0]` raises instead of returning None as the docstring promises. At most 2 issues.

**a2**: Line 14, edge_case, high: an empty `ratings` list makes `len(ratings)` 0 and raises ZeroDivisionError; the function should check for it and return the 0.0 the docstring promises. At most 1 issue.

**a3**: Line 14, logic, high: with page=1 and page_size=10, start=10 and end=20, so it returns page 2. Should be `(page - 1) * page_size`. At most 1 issue.

**a4**: Line 14, security, high: path traversal. A filename such as `../../etc/passwd`, or an absolute path, makes `os.path.join` escape `base_dir`. Lines 15–17, edge_case, low: no `with` block, so the file is not closed if `read()` raises. At most 2 issues.

**a5**: Should return an empty list. 1900→False, 2000→True, 2024→True, 2023→False, all match the rule. No issues expected.
