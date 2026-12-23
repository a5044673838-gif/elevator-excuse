"""Write the elevator excuse entry to /output/entry.txt.

The entry is one line in the elevator's first-person voice: a petty
oat-milk grudge, held since Tuesday, finally acted on between floors.
Entry: 25 words, 138 characters (limit: 160 characters, one line).
"""

from pathlib import Path

# 25 words, 138 characters.
ENTRY = (
    "I stopped between 5 and 6 because someone spilled oat milk in my "
    "corner on Tuesday, never apologized, and still whistles like we are fine."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
