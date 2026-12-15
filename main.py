import os

TEXT = "Good morning! I stayed up all night for this, so the least you can do is pretend it worked."


def write_entry() -> str:
    # Prefer the grader's /output; fall back to ./output for local runs.
    for directory in ("/output", "./output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(TEXT)
            return path
        except OSError:
            continue
    raise OSError("no writable output directory")


def main() -> None:
    assert 1 <= len(TEXT) <= 140 and TEXT.endswith(".")
    write_entry()


if __name__ == "__main__":
    main()
