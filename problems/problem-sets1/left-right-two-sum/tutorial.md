# Solution Tutorial

## Key Insights

1. **Left–right pointers**: Start `left` at 0 and `right` at `len(nums)-1`.
2. Sorted array lets us decide which pointer to move: if sum < target, move left; if sum > target, move right.
3. When `left >= right`, no pair exists.

## Algorithm

1. Initialize `left = 0`, `right = len(nums) - 1`.
2. While `left < right`:
   - If `nums[left] + nums[right] == target`, return `true`.
   - If sum < target, `left += 1`.
   - Else `right -= 1`.
3. Return `false`.

## Complexity Analysis

- **Time:** $O(n)$
- **Space:** $O(1)$
