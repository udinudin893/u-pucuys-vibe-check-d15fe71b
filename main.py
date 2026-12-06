import os
LINE = "My codebase is fifteen lines of code in a three-badge tuxedo, wearing an MIT license and a sealed AI transcript just to collect a $2 bounty for writing this one sentence."
MAX_CHARS = 199
def main():
    assert 1 <= len(LINE) <= MAX_CHARS
    assert LINE == LINE.strip()
    assert LINE.count(".") == 1
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return path
if __name__ == "__main__":
    main()
