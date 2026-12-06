from pathlib import Path


def main() -> None:
    line = "I'm the last slice in the box; six people split the bill, and nobody wants custody."
    Path("/output/entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
