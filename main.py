from pathlib import Path

# Fridge voice, drafted fresh for the 2 AM grumble.
LINE = "At 2:07 I'm still guarding 11-day-old soup, three olives, and yogurt expired Tuesday—peek again and I'm charging you rent, sweetheart."


def emit() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
