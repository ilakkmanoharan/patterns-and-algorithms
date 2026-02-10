# Solution Tutorial

## Key Insights

1. **Same-direction pointers**: `read` scans, `write` marks the next slot for a unique value.
2. Sorted array: a new unique value is detected when `nums[read] != nums[write-1]`.
3. When we see a new value, copy it to `nums[write]` and advance `write`.

## Algorithm

1. If empty, return 0. Else `write = 1`.
2. For `read` from 1 to end: if `nums[read] != nums[write-1]`, set `nums[write] = nums[read]`, `write += 1`.
3. Return `write`.

## Complexity Analysis

- **Time:** $O(n)$
- **Space:** $O(1)$
