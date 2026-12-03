import sys
from pathlib import Path


# Turn the file's text into a list of rows. Each row is a list of text values.
def get_rows(text: str) -> list[list[str]]:
    rows = [line.strip().split(",") for line in text.split("\n") if line.strip()]
    # Leave out the heading row
    return [row for row in rows if not row[0] == "first_name"]


def count_total(text: str) -> int:
    return len(get_rows(text))


def count_group(text: str, group: str) -> int:
    # Position 3 is the group column
    return len([row for row in get_rows(text) if row[3] == group])


# This part runs only when you type the word "subscribers"
if len(sys.argv) > 1 and sys.argv[1] == "subscribers":
    text = Path("data/subscribers.csv").read_text(encoding="utf-8")
    print("total:", count_total(text))
    for group in ["tea-curious", "gift-buyers", "daily-drinkers"]:
        print(group + ":", count_group(text, group))
