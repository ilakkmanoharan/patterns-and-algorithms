# Two Sum in Sorted Array

## Description

Given a **sorted** array of integers and a target value, return `true` if any two distinct elements sum to the target, otherwise `false`. Use left–right pointers starting from both ends and moving inward.

## Input Format

JSON object with:
- `nums`: A sorted array of integers (non-decreasing)
- `target`: Integer target sum

```json
{
  "nums": [1, 2, 4, 6, 8],
  "target": 10
}
```

## Output Format

Return a boolean: `true` if two distinct elements sum to target, else `false`.

```json
true
```

## Constraints

- $2 \leq \text{nums.length} \leq 10^5$
- $-10^9 \leq \text{nums}[i] \leq 10^9$
- $-10^9 \leq \text{target} \leq 10^9$
- Array is sorted in non-decreasing order

## Examples

### Example 1

**Input:**
```json
{"nums": [1, 2, 4, 6, 8], "target": 10}
```

**Output:**
```json
true
```

**Explanation:** 4 + 6 = 10. Left pointer at 4, right at 6.

### Example 2

**Input:**
```json
{"nums": [1, 3, 5], "target": 7}
```

**Output:**
```json
false
```

**Explanation:** No pair sums to 7.

### Example 3

**Input:**
```json
{"nums": [2, 2, 4], "target": 4}
```

**Output:**
```json
true
```

**Explanation:** 2 + 2 = 4 (same value but distinct indices).
