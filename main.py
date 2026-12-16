import os

TEXT = (
    "At 7:04 I slid a rent increase under your pillow: staying costs one snooze, "
    "leaving costs the cold floor, and you already signed by drooling on the contract."
)


def main():
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    assert "\n" not in TEXT and "  " not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
