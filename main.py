from pathlib import Path

ENTRY = (
    "Three stars. Maya, my human's sister, brings cheese; "
    "he forgets my dinner twice a week. But when I limped, "
    "he carried all 28 kilos of me home. Five stars."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, "entry must fit the 199-character limit"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
