import os

TEXT = (
    "I tried to get up at 7:03, but my bed called three witnesses"
    "—the blanket, the warm dent, and my left sock—and all three "
    "testified I was comfortable."
)


def main():
    assert 1 <= len(TEXT) <= 280, "entry outside 1-280 gate"
    assert "\n" not in TEXT and "  " not in TEXT, "entry must be one clean line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
