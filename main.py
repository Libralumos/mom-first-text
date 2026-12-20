from pathlib import Path

LINE = "I just learned to text and your father already blocked me for sending him 40 photos of the same tomato. Love, Mom"


def main() -> None:
    output_path = Path("/output") / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(f"{LINE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
