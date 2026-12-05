# Predictions

Write the prediction before running. Fill in the rest afterwards.

| Date | Code or command | My prediction | What happened | Why they differed |
|---|---|---|---|---|
| 2026-12-04 | `uv run try_it.py` (`import` example) | Check 1 passes and "first check passed" prints. Check 2 fails because `shout("gift")` gives "gift!", so Python stops with `AssertionError` and "second check passed" never prints. | "first check passed" printed, then `AssertionError` at line 5. The second message did not print. | They did not differ. |
| 2026-12-04 | `uv run say.py tea gift` (`sys.argv` example) | Line 1 prints 3 because the list is `["say.py", "tea", "gift"]`. Line 2 prints tea because `sys.argv[1]` is tea. | Printed `3`, then `tea`. | They did not differ. |
| 2026-12-04 | `.append()` example: append "Ana" and "Ben" to an empty list, then `print(names)` and `print(len(names))` | `print(names)` shows `['Ana', 'Ben']` and `len(names)` shows 2. | Printed `['Ana', 'Ben']`, then `2`. | They did not differ. |
| 2026-12-04 | `count_group` with `count = 0` moved inside the `for` loop; row groups: tea-curious, tea-curious, gift-buyers; asking for "tea-curious" | It returns 0, not 2, because `count = 0` is inside the loop, so it resets on every row. The last row is gift-buyers, which does not match, so it ends at 0. | Printed `0`. | They did not differ. |
| 2026-12-04 | Modify: `count = 0` moved back above the `for` loop; same rows; asking for "tea-curious" | It prints 2 because count starts at 0 above the loop and only goes up when the group matches, and it matched twice. | Printed `2`. | They did not differ. |
| 2026-12-04 | `uv run checks.py` after adding `count_consent` | It prints "all checks passed", not 2. `count` goes 0, 1, 1, 2, so `count_consent` returns 2. The assert checks 2 == 2 quietly, and since it is true the last print runs. | Printed "all checks passed". | They did not differ. |
| 2026-12-05 | A classmate clones the repo on a new computer; `.claude/settings.json` turns marketing on; I have version 1.2.0 (not run) | "that class mate need to install + env first, and they wioo only get exactly 1.2.0 .otherwise he will get a newerr 1.x version" | Not tested: no fresh clone was tried. From reading the settings: the plugin needs installing, `uv sync` is only for the Python program, and no plugin version is pinned. | Not compared with a real run. |
