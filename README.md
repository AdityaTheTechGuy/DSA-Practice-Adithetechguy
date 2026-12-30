# DSA Practice

This repository contains my solutions to daily data structures and algorithms
practice problems. Each day's work is kept in its own folder.

## Run the tests

Python 3 is required. Each day's folder contains its own `run_tests.py`.
Change to the folder you want to test, then run:

```powershell
py -3 .\run_tests.py
```

On macOS or Linux:

```bash
python3 run_tests.py
```

The runner prints PASS/FAIL and runtime for each test, then exits with a
nonzero status if any test fails.

For a problem that reads from stdin, run its solution file from that day's
folder. For example:

```powershell
Get-Content .\input.txt -Raw | py -3 .\solutions.py
```

## Authorship and AI assistance

AI generated the initial workspace boilerplate, including the folder setup,
solution stubs, test runner, and this README. I write the algorithmic logic
myself.
