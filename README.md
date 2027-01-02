# FDE Ramp

This repository contains two small Python utilities:

- **Expense tracker** (`tracker.py`) adds expenses interactively, stores them in `expenses.json`, and keeps totals by category.
- **Log analyser** (`log_analyser.py`) reads a text log and counts lines by `INFO`, `WARNING`, `ERROR`, and `DEBUG` level. It also lists the three most common error lines.

## Run the expense tracker

From the repository folder:

```powershell
python tracker.py
```

Enter a category and positive amount. Type `done` at either prompt to finish.

Example output:

```text
1 expenses, total 12.50
{'groceries': 12.5}
```

## Run the log analyser

```powershell
python log_analyser.py sample.log
```

Add `--json` for machine-readable output:

```powershell
python log_analyser.py sample.log --json
```

Use `--level` to include only one level:

```powershell
python log_analyser.py sample.log --level ERROR --json
```

Example output:

```json
{
  "total_lines": 12,
  "by_level": {
    "INFO": 5,
    "WARNING": 2,
    "ERROR": 3
  },
  "top_errors": [
    [
      "2027-01-02 08:00:08 ERROR Failed to connect to database",
      2
    ],
    [
      "2027-01-02 08:00:22 ERROR Timeout while reading cache",
      1
    ]
  ],
  "first_timestamp": "2027-01-02 08:00:01",
  "last_timestamp": "2027-01-02 08:00:25",
  "errors_per_hour": {
    "2027-01-02 08:00": 3
  }
}
```
