# Is Array Palindrome

## Description

Given an array of characters, return `true` if it reads the same forward and backward (palindrome), else `false`. Use left–right pointers moving inward from both ends.

## Input Format

JSON object with:
- `arr`: Array of single-character strings

```json
{
  "arr": ["a", "b", "b", "a"]
}
```

## Output Format

Return a boolean.

```json
true
```

## Constraints

- $0 \leq \text{arr.length} \leq 10^5$

## Examples

### Example 1

**Input:**
```json
{"arr": ["a", "b", "b", "a"]}
```

**Output:**
```json
true
```

### Example 2

**Input:**
```json
{"arr": ["a", "b", "c"]}
```

**Output:**
```json
false
```

### Example 3

**Input:**
```json
{"arr": []}
```

**Output:**
```json
true
```

**Explanation:** Empty array is a palindrome.
