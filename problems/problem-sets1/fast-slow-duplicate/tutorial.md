# Solution Tutorial

## Key Insights

1. **Array as linked list**: Treat index `i` as a node pointing to `nums[i]`. The duplicate creates a cycle.
2. **Floyd's algorithm**: Phase 1 — slow advances 1, fast advances 2 until they meet. Phase 2 — reset one to 0, advance both 1 step until they meet at the cycle entrance.
3. The cycle entrance index equals the duplicate value (values in [1,n], indices 0..n).

## Algorithm

1. Phase 1: `slow = fast = 0`. Loop: `slow = nums[slow]`, `fast = nums[nums[fast]]` until `slow == fast`.
2. Phase 2: `find = 0`. Loop: `find = nums[find]`, `slow = nums[slow]` until `find == slow`.
3. Return `find` (the cycle entrance = duplicate value).

## Complexity Analysis

- **Time:** $O(n)$
- **Space:** $O(1)$
