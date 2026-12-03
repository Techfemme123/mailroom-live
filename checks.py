from pathlib import Path

from mailroom import count_group, count_total

text = Path("data/subscribers.csv").read_text(encoding="utf-8")

# Expected numbers, given before the code was written
assert count_total(text) == 24
assert count_group(text, "tea-curious") == 8
assert count_group(text, "gift-buyers") == 8
assert count_group(text, "daily-drinkers") == 8

print("all checks passed")
