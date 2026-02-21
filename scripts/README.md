# Scripts

- **`run_tests.py`** — Run a task’s `reference.py` against its `tests.json`. Use for any problem/task.

  ```bash
  # From repo root, pass the task directory:
  python scripts/run_tests.py problems/problem-sets1/left-right-two-sum
  python scripts/run_tests.py problems/problem-sets2/robot-energy-strip

  # Or from inside a task directory (current dir = task):
  python ../scripts/run_tests.py
  # or, if you added scripts to PATH:
  python scripts/run_tests.py .
  ```

  Supports both test formats: flat list `[{name, input, output}]` and wrapped `{tests: [{name, input, expected_output}]}`.
