"""Validate unique I/O addresses in an io-map CSV."""
import csv
import sys

def main(path):
    seen = {}
    errors = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        for line, row in enumerate(csv.DictReader(f), start=2):
            kind = (row.get("kind") or "").strip().lower()
            address = (row.get("address") or "").strip().upper()
            if kind not in {"input", "output"} or not address:
                errors.append(f"Line {line}: missing/invalid kind or address")
                continue
            key = (kind, address)
            if key in seen:
                errors.append(f"Line {line}: duplicate {kind} address {address}")
            seen[key] = line
    if errors:
        print("\n".join(errors))
        return 1
    print(f"OK: {len(seen)} unique I/O entries")
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
