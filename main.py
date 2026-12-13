import os

TEXT = "At 9:04 my boss forwarded my own email back to me as his idea, cc'ing his boss, so I replied that I completely agreed with myself."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    os.chmod(entry_path, 0o644)
    print(TEXT)


if __name__ == "__main__":
    main()
