from pathlib import Path


OUTPUT_FILE = Path("/output/entry.txt")


def main() -> None:
    line = (
        "I'm the last slice in the box. "
        "They split the bill six ways and nobody wants custody."
    )
    OUTPUT_FILE.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
