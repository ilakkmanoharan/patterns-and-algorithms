# Solution Tutorial

## Key Insights

1. **Fast-slow pointers**: `slow` advances 1, `fast` advances 2 per step.
2. When `fast + 2 >= n`, `slow` is at the middle index (left-of-center for even length).
3. Loop condition: `fast + 2 < len(nums)` ensures we stop correctly.

## Algorithm

1. `slow = 0`, `fast = 0`.
2. While `fast + 2 < len(nums)`: `slow += 1`, `fast += 2`.
3. Return `nums[slow]`.

## Complexity Analysis

- **Time:** $O(n)$
- **Space:** $O(1)$
