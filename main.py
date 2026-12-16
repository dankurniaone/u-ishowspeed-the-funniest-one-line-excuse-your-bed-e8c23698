import os

LINE = (
    "I checked your calendar at 6:58: your 9 a.m. moved, so I filed "
    "your absence as 'medical - horizontal' and told the alarm to keep it quiet."
)


def main():
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
