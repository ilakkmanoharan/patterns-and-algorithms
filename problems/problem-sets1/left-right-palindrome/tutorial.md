# Solution Tutorial

## Key Insights

1. **Left–right pointers**: Start at both ends, compare and move inward.
2. If any pair differs, return `false`.
3. Empty or single-element arrays are palindromes.

## Algorithm

1. `left = 0`, `right = len(arr) - 1`.
2. While `left < right`: if `arr[left] != arr[right]`, return `false`; else `left += 1`, `right -= 1`.
3. Return `true`.

## Complexity Analysis

- **Time:** $O(n)$
- **Space:** $O(1)$
