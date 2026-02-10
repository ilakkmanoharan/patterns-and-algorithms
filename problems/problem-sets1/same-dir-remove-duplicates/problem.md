# Remove Duplicates In-Place

## Description

Given a **sorted** array of integers, remove duplicates in-place so each value appears at most once. Use **same-direction pointers**: one read pointer scans the array, one write pointer marks the next position for a unique value. Return the count of unique elements (the new logical length).

## Input Format

JSON object with:
- `nums`: Sorted array of integers (non-decreasing). You will modify it in-place; the first `k` elements should be the unique values, where `k` is your return value.

```json
{
  "nums": [1, 1, 2, 2, 2, 3]
}
```

## Output Format

Return the number of unique elements (integer). The first `k` elements of `nums` must be the unique values in order.

```json
3
```

## Constraints

- $0 \leq \text{nums.length} \leq 10^5$
- Array is sorted in non-decreasing order

## Examples

### Example 1

**Input:**
```json
{"nums": [1, 1, 2, 2, 2, 3]}
```

**Output:**
```json
3
```

**Explanation:** Unique values are [1, 2, 3]. First 3 elements become [1, 2, 3].

### Example 2

**Input:**
```json
{"nums": [1, 2, 3]}
```

**Output:**
```json
3
```

### Example 3

**Input:**
```json
{"nums": []}
```

**Output:**
```json
0
```
