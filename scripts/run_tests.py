#!/usr/bin/env python3
"""
Run reference.py against every test in a task's tests.json.
Use from repo root or pass the task directory.

  python scripts/run_tests.py
  python scripts/run_tests.py problems/problem-sets1/left-right-two-sum
  python scripts/run_tests.py problems/problem-sets2/robot-energy-strip

Supports two tests.json shapes:
  - List of {name, input, output}  (e.g. problem-sets2)
  - {tests: [{name, input, expected_output}]}  (e.g. problem-sets1)

Exit 0 if all pass, 1 otherwise.
"""
import json
import os
import subprocess
import sys


def get_tests_and_dir(path_arg=None):
    if path_arg:
        task_dir = os.path.abspath(path_arg)
    else:
        task_dir = os.getcwd()
    tests_path = os.path.join(task_dir, "tests.json")
    if not os.path.isfile(tests_path):
        print(f"tests.json not found: {tests_path}", file=sys.stderr)
        sys.exit(2)
    with open(tests_path) as f:
        data = json.load(f)
    if isinstance(data, list):
        tests = data
        expected_key = "output"
    else:
        tests = data.get("tests", data)
        expected_key = "expected_output"
    return task_dir, tests, expected_key


def main():
    path_arg = sys.argv[1] if len(sys.argv) > 1 else None
    task_dir, tests, expected_key = get_tests_and_dir(path_arg)
    reference_py = os.path.join(task_dir, "reference.py")
    if not os.path.isfile(reference_py):
        print(f"reference.py not found: {reference_py}", file=sys.stderr)
        sys.exit(2)

    failed = []
    for t in tests:
        name = t.get("name", "?")
        inp = t["input"]
        want = t.get(expected_key)
        if want is None:
            failed.append((name, f"missing '{expected_key}' in test", None))
            continue
        proc = subprocess.run(
            [sys.executable, reference_py],
            input=json.dumps(inp).encode(),
            capture_output=True,
            timeout=30,
            cwd=task_dir,
        )
        if proc.returncode != 0:
            failed.append((name, f"exit code {proc.returncode}", proc.stderr.decode()))
            continue
        out = proc.stdout.decode().strip()
        try:
            got = json.loads(out)
        except json.JSONDecodeError as e:
            failed.append((name, f"invalid JSON: {e}", out))
            continue
        if got != want:
            failed.append((name, f"expected {want}, got {got}", None))

    if failed:
        for name, msg, extra in failed:
            print(f"FAIL {name}: {msg}")
            if extra:
                print((extra[:500] + "..." if len(extra) > 500 else extra))
        sys.exit(1)
    print(f"All {len(tests)} tests passed.")
    sys.exit(0)


if __name__ == "__main__":
    main()
