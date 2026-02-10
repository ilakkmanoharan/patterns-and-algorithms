# Move Zeros to End

## Description

Given an array of integers, move all zeros to the end while keeping the relative order of non-zero elements. Use **same-direction pointers**: one read pointer scans, one write pointer marks where to place the next non-zero. Do it in-place and return the array (with zeros at the end).

## Input Format

JSON object with:
- `nums`: Array of integers

```json
{
  "nums": [0, 1, 0, 3, 12]
}
```

## Output Format

Return the modified array with zeros at the end. (In-place; the first part holds non-zeros in order.)

```json
[1, 3, 12, 0, 0]
```

## Constraints

- $0 \leq \text{nums.length} \leq 10^5$
- $-10^9 \leq \text{nums}[i] \leq 10^9$

## Examples

### Example 1

**Input:**
```json
{"nums": [0, 1, 0, 3, 12]}
```

**Output:**
```json
[1, 3, 12, 0, 0]
```

### Example 2

**Input:**
```json
{"nums": [1, 2, 3]}
```

**Output:**
```json
[1, 2, 3]
```

### Example 3

**Input:**
```json
{"nums": [0, 0, 1]}
```

**Output:**
```json
[1, 0, 0]
```
