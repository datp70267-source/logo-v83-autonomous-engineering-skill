"""Check that test cases contain status and evidence fields."""
import json
import sys

def main(path):
    data = json.load(open(path, encoding="utf-8"))
    errors = []
    for i, test in enumerate(data.get("tests", []), 1):
        for key in ("id", "name", "status", "evidence"):
            if key not in test:
                errors.append(f"Test {i}: missing {key}")
        if test.get("status") not in {"not_run", "pass", "fail", "blocked"}:
            errors.append(f"Test {i}: invalid status")
    if errors:
        print("\n".join(errors))
        return 1
    print("Test report structure OK")
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
