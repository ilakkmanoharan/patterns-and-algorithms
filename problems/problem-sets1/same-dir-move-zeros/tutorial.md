# Solution Tutorial

## Key Insights

1. **Same-direction pointers**: `read` scans; `write` marks where to place the next non-zero.
2. First pass: copy every non-zero to `nums[write]`, advance `write`.
3. Second pass: fill positions `write` to end with 0.

## Algorithm

1. `write = 0`. For each `read`: if `nums[read] != 0`, set `nums[write] = nums[read]`, `write += 1`.
2. For `i` from `write` to end: set `nums[i] = 0`.
3. Return `nums`.

## Complexity Analysis

- **Time:** $O(n)$
- **Space:** $O(1)$
