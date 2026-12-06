"""Indonesia in One Line — make.fun entry.

Writes the entry line to /output/entry.txt, exactly as the
competition's program/v1 harness expects.
"""

from pathlib import Path

LINE = (
    "Stand atop Borobudur in Indonesia at sunrise: jungle mist below you, "
    "Merapi smoking on the horizon, 1,200-year-old stone Buddhas catching "
    "first light \u2014 no photo holds this; come stand in it."
)


def main() -> None:
    # The gate accepts only a single UTF-8 line of 1 to 280 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 280, len(LINE)
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
    except OSError:
        target = Path("output") / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
