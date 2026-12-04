from pathlib import Path

from mailroom import count_consent, count_group, count_total

text = Path("data/subscribers.csv").read_text(encoding="utf-8")

# Expected numbers, given before the code was written
assert count_total(text) == 24
assert count_group(text, "tea-curious") == 8
assert count_group(text, "gift-buyers") == 8
assert count_group(text, "daily-drinkers") == 8

# Consent check: made-up rows, expected number given before the code
consent_text = "Ana,One,ana@example.com,tea-curious,2026-01-01,waitlist form\nBen,Two,ben@example.com,gift-buyers,2026-01-02,website form\nCal,Three,cal@example.com,tea-curious,2026-01-03,waitlist form"
assert count_consent(consent_text, "waitlist form") == 2

print("all checks passed")
