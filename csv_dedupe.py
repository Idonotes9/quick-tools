import sys, csv, argparse

def dedupe(rows, keys):
    seen = set()
    for row in rows:
        key = tuple(row[k] for k in keys) if keys else tuple(row.values())
        if key in seen:
            continue
        seen.add(key)
        yield row

def main():
    p = argparse.ArgumentParser(description="Remove duplicate rows from CSV.")
    p.add_argument("input", help="Path to CSV file")
    p.add_argument("--by", nargs="+", default=[], help="Column names to use as key")
    args = p.parse_args()

    with open(args.input, newline="", encoding="utf-8", errors="ignore") as f:
        r = csv.DictReader(f)
        w = csv.DictWriter(sys.stdout, fieldnames=r.fieldnames)
        w.writeheader()
        for row in dedupe(r, args.by):
            w.writerow(row)

if __name__ == "__main__":
    main()
