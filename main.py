import os

LINE = (
    "LINH, 47 HELLOS WAS MY THUMB. PHO IS READY, GINGER ASIDE LIKE ALWAYS. "
    "I SENT YOUR BOWL TO THE FAMILY GROUP. LOVE, MOM"
)

def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    assert os.path.isfile(path)


if __name__ == "__main__":
    main()
