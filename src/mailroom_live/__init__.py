def count_for(counts: dict[str, int], kind: str) -> int:
    return counts.get(kind, 0)


def main() -> None:
    letters: list[str] = ["bill", "letter", "bill"]
    counts: dict[str, int] = {}

    for kind in letters:
        counts[kind] = count_for(counts, kind) + 1

    print(letters[0])
    print(counts["bill"])
    print(count_for(counts, "parcel"))
