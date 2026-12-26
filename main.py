from pathlib import Path

ENTRY = (
    "Sorry about the charcoal, but you ignored my crumb tray for a month, "
    "poked me with a fork, and called setting 3 'lightly golden'—so I upgraded to revenge."
)
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path = OUTPUT_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
