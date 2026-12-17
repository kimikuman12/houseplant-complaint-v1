"""Write the houseplant's one-line complaint to entry.txt."""

from pathlib import Path

ENTRY = (
    "Seven days, no water — the cactus left a thimble of water by my pot with "
    "a note saying 'hang in there.' Congrats: you've been out-parented by a cactus."
)


def main() -> None:
    # Gate: one UTF-8 line of 1-160 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 160 and ENTRY.strip() and "\n" not in ENTRY
    output_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
