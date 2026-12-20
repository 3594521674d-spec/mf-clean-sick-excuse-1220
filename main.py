from pathlib import Path

ENTRY = (
    "Can't come in—I sneezed out one of my contact lenses at the Dunkin' "
    "drive-thru, and we're both too shaken up to drive."
)


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
