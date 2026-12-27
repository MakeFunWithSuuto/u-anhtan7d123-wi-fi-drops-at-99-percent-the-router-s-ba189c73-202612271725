from pathlib import Path
import sys

EXCUSE = (
    "At 50% you just hit retry. "
    "99% is the only way you'll unplug me for a 30-second nap."
)

MAX_CHARS = 180


def build_excuse() -> str:
    line = EXCUSE.strip()
    if not line or "\n" in line or "\r" in line:
        raise ValueError("Excuse must be a non-empty single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"Excuse exceeds {MAX_CHARS} characters: {len(line)}")
    return line


def main() -> None:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(build_excuse(), encoding="utf-8")


if __name__ == "__main__":
    main()
