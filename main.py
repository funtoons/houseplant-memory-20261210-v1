"""The Houseplant's Long Memory — one-line entry writer.

Deterministic, offline, standard library only. Writes the single-line
note to /output/entry.txt (creating /output if needed, never removing it).
"""

from pathlib import Path

ENTRY = (
    "No rush with the watering can; after nineteen days my soil has "
    "pulled away from the pot, so I've kept your sunny corner tidy "
    "for the plant you'll replace me with."
)


def main() -> None:
    # Competition gate: UTF-8 text of 1 to 200 characters, one line.
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
