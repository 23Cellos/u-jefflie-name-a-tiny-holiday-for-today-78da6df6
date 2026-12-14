"""Write the tiny-holiday entry to /output/entry.txt, falling back to ./entry.txt."""

from pathlib import Path

ENTRY = (
    "Both-Hands Mug Day: wrap cold hands around a warm mug, "
    "refuse to multitask for a whole minute, and let it warm you back."
)

assert 1 <= len(ENTRY) <= 140, len(ENTRY)
assert ENTRY == ENTRY.strip() and "\n" not in ENTRY


OUTPUT_DIR = Path("/output")
FALLBACK_PATH = Path("entry.txt")


def _write(path: Path) -> Path:
    """Write ENTRY exactly, with no trailing newline, and return its path."""
    path.write_text(ENTRY, encoding="utf-8")
    return path


def destination() -> Path:
    try:
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        return _write(OUTPUT_DIR / "entry.txt")
    except OSError:
        return _write(FALLBACK_PATH)


def main() -> Path:
    path = destination()
    print(ENTRY)
    return path


if __name__ == "__main__":
    main()
