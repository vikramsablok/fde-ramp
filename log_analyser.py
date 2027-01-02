import argparse, json, re
from collections import Counter

LEVELS = ("ERROR", "WARNING", "INFO", "DEBUG")

def analyse(path):
    counts = Counter()
    errors = Counter()
    total = 0
    with open(path, encoding="utf-8", errors="ignore") as f:
        for line in f:
            total += 1
            for level in LEVELS:
                if re.search(rf"\b{level}\b", line):
                    counts[level] += 1
                    if level == "ERROR":
                        errors[line.strip()] += 1
                    break
    return {"total_lines": total, "by_level": dict(counts),
            "top_errors": errors.most_common(3)}

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Summarise a log file by level")
    p.add_argument("path")
    p.add_argument("--json", action="store_true")
    args = p.parse_args()
    result = analyse(args.path)
    print(json.dumps(result, indent=2) if args.json else result)
