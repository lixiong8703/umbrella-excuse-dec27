import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from line import LINE


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    assert "\t" not in LINE and "  " not in LINE
    assert "\r" not in LINE
    for token in ("hundred drizzles",
                  "bus-stop puddle",
                  "snapped two of my ribs",
                  "workplace injury"):
        assert token in LINE, token
    assert LINE[0].isupper() and LINE.endswith(".") and LINE.count(".") == 1
    # Entry-specific structure: one em dash, ordered excuse beats.
    assert len(LINE) == 184 and len(LINE.split()) == 32
    assert LINE.count("\u2014") == 1 and LINE.count(",") == 3
    assert LINE.startswith("Look, ") and LINE.endswith("not quitting.")
    assert "sideways gust" in LINE
    assert LINE.index("hundred drizzles") < LINE.index("bus-stop puddle")
    assert LINE.index("snapped two of my ribs") < LINE.index("workplace injury")
    assert LINE.count("-") == 1 and not any(ch.isdigit() for ch in LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
