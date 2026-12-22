import os

ENTRY = (
    "Tell my charger I loved her, and whatever you do, "
    "don't read my search history at the funeral."
)


def main():
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
