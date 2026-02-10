# Find Duplicate via Floyd Cycle

## Description

Given an array of `n+1` integers where each value is in `[1, n]`, exactly one value appears twice. All others appear once. Find and return the duplicate. Use **Floyd's cycle detection** (fast–slow pointers): treat `nums[i]` as the "next" pointer. There is a cycle because of the duplicate; the cycle entrance is the duplicate value.

## Input Format

JSON object with:
- `nums`: Array of length n+1, values in [1, n], exactly one duplicate

```json
{
  "nums": [1, 3, 4, 2, 2]
}
```

## Output Format

Return the duplicate integer.

```json
2
```

## Constraints

- $2 \leq \text{nums.length} \leq 10^5$
- $1 \leq \text{nums}[i] \leq \text{nums.length} - 1$
- Exactly one value appears twice

## Examples

### Example 1

**Input:**
```json
{"nums": [1, 3, 4, 2, 2]}
```

**Output:**
```json
2
```

### Example 2

**Input:**
```json
{"nums": [2, 2, 2, 2]}
```

**Output:**
```json
2
```

**Explanation:** All elements are 2 (technically n=3, duplicate is 2).

### Example 3

**Input:**
```json
{"nums": [1, 1]}
```

**Output:**
```json
1
```
