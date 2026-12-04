import sys
from pathlib import Path


# Turn the file's text into a list of rows. Each row is a list of text values.
def get_rows(text: str) -> list[list[str]]:
    rows: list[list[str]] = []
    for line in text.split("\n"):
        if line.strip():
            rows.append(line.strip().split(","))

    # Leave out the heading row
    data_rows: list[list[str]] = []
    for row in rows:
        if not row[0] == "first_name":
            data_rows.append(row)
    return data_rows


def count_total(text: str) -> int:
    return len(get_rows(text))


def count_group(text: str, group: str) -> int:
    count = 0
    for row in get_rows(text):
        # Position 3 is the group column
        if row[3] == group:
            count += 1
    return count


def count_consent(text: str, consent: str) -> int:
    count = 0
    for row in get_rows(text):
        # Position 5 is the consent column
        if row[5] == consent:
            count += 1
    return count


# This part runs only when you type the word "subscribers"
if len(sys.argv) > 1 and sys.argv[1] == "subscribers":
    text = Path("data/subscribers.csv").read_text(encoding="utf-8")
    print("total:", count_total(text))
    for group in ["tea-curious", "gift-buyers", "daily-drinkers"]:
        print(group + ":", count_group(text, group))
