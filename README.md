# quick-tools

Very small collection of tiny Python utilities. No dependencies, just pure Python.

## Tools
- `textstats.py` — count lines, words, characters in a text file.
- `csv_dedupe.py` — remove duplicate rows from a CSV by selected column(s).

## Usage
```bash
# text stats
python textstats.py path/to/file.txt

# csv dedupe by column "email"
python csv_dedupe.py path/to/input.csv --by email > output.csv
```
