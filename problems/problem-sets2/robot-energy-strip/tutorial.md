# Robot Energy Strip — Tutorial (Segment Tree)

## 1) What you’re asked to do

You maintain an array `energy[1..N]` under two operations:

- `sum(l, r)`: return `energy[l] + ... + energy[r]`
- `update(i, v)`: set `energy[i] = v`

If you recompute a sum by looping from `l` to `r`, worst-case time per query is `O(N)`, which is too slow for `N,Q` up to `100000`.

## 2) Key idea: store interval summaries

A **segment tree** stores sums for ranges:

- The root stores the sum of the whole array.
- Each node stores the sum of its interval.
- Children split the interval into left half and right half.

So you can answer `sum(l, r)` by combining only `O(log N)` nodes whose intervals exactly cover `[l, r]`.

## 3) Why updates are fast

When you do `update(i, v)`, only ranges that contain index `i` change.

That’s exactly one node per tree level → `O(log N)` nodes.

## 4) Iterative segment tree used in reference.py

We use a power-of-two base `size`:

- Leaves are stored at indices `[size .. size+N-1]`
- Parents are stored above them, where:
  - `tree[p] = tree[2p] + tree[2p+1]`

### Range query (inclusive)

We convert `[l, r]` (0-based) to leaf pointers and climb upward, adding segments when pointers are at “useful boundaries”.

## 5) Complexity

```text
Build:  O(N)
Sum:    O(log N)  per operation
Update: O(log N)  per operation
Space:  O(N)