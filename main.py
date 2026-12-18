from pathlib import Path

# One sentence, seventeen words: the excuse and its delayed punchline.
LINE = "Sorry, my brain filed the meeting under 'future me's problem,' and future me just opened the folder."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
