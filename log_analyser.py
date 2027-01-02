import argparse, json, re
from collections import Counter

LEVELS = ("ERROR", "WARNING", "INFO", "DEBUG")
TIMESTAMP_RE = re.compile(r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})")

def analyse(path, level=None):
    counts = Counter()
    errors = Counter()
    timestamps = []
    errors_per_hour = Counter()
    total = 0
    with open(path, encoding="utf-8", errors="ignore") as f:
        for line in f:
            total += 1
            timestamp_match = TIMESTAMP_RE.match(line)
            timestamp = timestamp_match.group(1) if timestamp_match else None
            if timestamp:
                timestamps.append(timestamp)
            for line_level in LEVELS:
                if re.search(rf"\b{line_level}\b", line):
                    if line_level == "ERROR" and timestamp:
                        hour = timestamp[:13] + ":00"
                        errors_per_hour[hour] += 1
                    if level and line_level != level:
                        break
                    counts[line_level] += 1
                    if line_level == "ERROR":
                        errors[line.strip()] += 1
                    break
    if level:
        total = sum(counts.values())
    return {
        "total_lines": total,
        "by_level": dict(counts),
        "top_errors": errors.most_common(3) if level in (None, "ERROR") else [],
        "first_timestamp": min(timestamps) if timestamps else None,
        "last_timestamp": max(timestamps) if timestamps else None,
        "errors_per_hour": dict(sorted(errors_per_hour.items())),
    }

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Summarise a log file by level")
    p.add_argument("path")
    p.add_argument("--json", action="store_true")
    p.add_argument("--level", choices=LEVELS, help="Only include this log level")
    args = p.parse_args()
    result = analyse(args.path, args.level)
    print(json.dumps(result, indent=2) if args.json else result)
