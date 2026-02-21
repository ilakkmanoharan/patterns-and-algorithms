According to a document from (DATE), your example format expects: a `problem.md` with sections (Description / Input Format / Output Format / Constraints / Examples) and a `reference.py` that exposes `solve(input_data)` and reads/writes JSON on stdin/stdout with a “DO NOT EDIT BELOW THIS LINE” guard.  

Below are the four requested files for **Robot Energy Strip (Segment Tree)**.

---

## problem.md

````md
# Robot Energy Strip

## Description

A robot lives on a straight **1 × N** strip of tiles. Each tile `i` has an integer energy value `energy[i]`.

You will receive a list of operations:

- **Range query**: collect the total energy from tile `l` to tile `r` (inclusive).
- **Point update**: change the energy of a single tile.

Return the results of all range queries **in order**.

This problem is designed to require a data structure that supports fast range sums and fast point updates.

## Input Format

A JSON object with:

- `energy`: array of integers, length `N`
- `ops`: array of operations, each operation is one of:
  - `{"type": "sum", "l": <int>, "r": <int>}` (1-indexed, inclusive)
  - `{"type": "update", "i": <int>, "v": <int>}` (1-indexed)

```json
{
  "energy": [4, 1, 7, 3, 2],
  "ops": [
    {"type": "sum", "l": 2, "r": 4},
    {"type": "update", "i": 3, "v": 10},
    {"type": "sum", "l": 1, "r": 5}
  ]
}
````

## Output Format

Return a JSON array of integers: one integer per `sum` operation.

```json
[11, 20]
```

## Constraints

* `1 ≤ N ≤ 100000`
* `1 ≤ len(ops) ≤ 100000`
* `-10^9 ≤ energy[i], v ≤ 10^9`
* For every `sum` operation: `1 ≤ l ≤ r ≤ N`
* For every `update` operation: `1 ≤ i ≤ N`
* The sum of any queried range fits in a 64-bit signed integer.

## Examples

### Example 1

**Input:**

```json
{"energy":[4,1,7,3,2],"ops":[{"type":"sum","l":2,"r":4},{"type":"update","i":3,"v":10},{"type":"sum","l":1,"r":5}]}
```

**Output:**

```json
[11, 20]
```

**Explanation:**

* sum(2..4) = 1 + 7 + 3 = 11
* update(3) = 10, array becomes [4, 1, 10, 3, 2]
* sum(1..5) = 4 + 1 + 10 + 3 + 2 = 20

### Example 2

**Input:**

```json
{"energy":[-5,2,9],"ops":[{"type":"sum","l":1,"r":3},{"type":"update","i":1,"v":5},{"type":"sum","l":1,"r":1}]}
```

**Output:**

```json
[6, 5]
```

### Example 3

**Input:**

```json
{"energy":[1],"ops":[{"type":"sum","l":1,"r":1},{"type":"update","i":1,"v":7},{"type":"sum","l":1,"r":1}]}
```

**Output:**

```json
[1, 7]
```

````

