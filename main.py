import os

LIE = "It's just a one-line change, I tested it on my machine, and I'll definitely be online all weekend if anything breaks."

def main():
    assert 1 <= len(LIE) <= 140
    assert "\n" not in LIE
    assert LIE.strip() == LIE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LIE)

if __name__ == "__main__":
    main()
