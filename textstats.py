import sys
from pathlib import Path

def text_stats(path: str) -> tuple[int, int, int]:
    data = Path(path).read_text(encoding="utf-8", errors="ignore")
    lines = data.splitlines()
    words = data.split()
    return len(lines), len(words), len(data)

def main():
    if len(sys.argv) < 2:
        print("Usage: python textstats.py <file.txt>")
        sys.exit(1)
    l, w, c = text_stats(sys.argv[1])
    print(f"lines={l} words={w} chars={c}")

if __name__ == "__main__":
    main()
