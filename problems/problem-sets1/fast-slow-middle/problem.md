# Middle Element via Fast-Slow

## Description

Given a non-empty array of integers, return the **middle element** using the fast–slow pointer technique. The slow pointer advances 1 step per iteration; the fast pointer advances 2 steps. When the fast pointer reaches (or passes) the end, the slow pointer is at the middle. Return the element at that index.

For even-length arrays, return the element at index `(n-1)//2` (left of center).

## Input Format

JSON object with:
- `nums`: Array of integers

```json
{
  "nums": [1, 2, 3, 4, 5]
}
```

## Output Format

Return the middle element (integer).

```json
3
```

## Constraints

- $1 \leq \text{nums.length} \leq 10^5$

## Examples

### Example 1

**Input:**
```json
{"nums": [1, 2, 3, 4, 5]}
```

**Output:**
```json
3
```

**Explanation:** Odd length; middle index 2 has value 3.

### Example 2

**Input:**
```json
{"nums": [10, 20, 30, 40]}
```

**Output:**
```json
20
```

**Explanation:** Even length; left-of-center index 1 has value 20.

### Example 3

**Input:**
```json
{"nums": [7]}
```

**Output:**
```json
7
```
