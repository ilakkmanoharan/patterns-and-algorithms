"""
Reference solution for: Robot Energy Strip

Supports:
- Range sum queries on an array
- Point updates

Uses an iterative segment tree.

Time Complexity:
- Build: O(N)
- Each sum/update: O(log N)

Space Complexity: O(N)
"""

import json
import sys
from typing import Any, Dict, List


class SegTreeSum:
    """
    Iterative segment tree for range sums.
    Indices for external API are 0-based; the problem is 1-based.
    """

    def __init__(self, arr: List[int]) -> None:
        n = len(arr)
        size = 1
        while size < n:
            size <<= 1
        self.n = n
        self.size = size
        self.t = [0] * (2 * size)
        # build leaves
        for i, v in enumerate(arr):
            self.t[size + i] = v
        # build parents
        for p in range(size - 1, 0, -1):
            self.t[p] = self.t[2 * p] + self.t[2 * p + 1]

    def update(self, idx0: int, value: int) -> None:
        """Set arr[idx0] = value."""
        p = self.size + idx0
        self.t[p] = value
        p //= 2
        while p >= 1:
            self.t[p] = self.t[2 * p] + self.t[2 * p + 1]
            p //= 2

    def query(self, l0: int, r0: int) -> int:
        """Return sum over [l0, r0] inclusive."""
        l = self.size + l0
        r = self.size + r0
        s = 0
        while l <= r:
            if (l & 1) == 1:
                s += self.t[l]
                l += 1
            if (r & 1) == 0:
                s += self.t[r]
                r -= 1
            l //= 2
            r //= 2
        return s


def solve(input_data: Dict[str, Any]) -> List[int]:
    """
    Process robot energy operations.

    Args:
        input_data:
            {
              "energy": [int, ...],
              "ops": [{"type":"sum","l":..,"r":..} or {"type":"update","i":..,"v":..}, ...]
            }

    Returns:
        List of results for all "sum" ops in order.
    """
    energy: List[int] = input_data["energy"]
    ops: List[Dict[str, Any]] = input_data["ops"]

    st = SegTreeSum(energy)
    out: List[int] = []

    for op in ops:
        t = op["type"]
        if t == "sum":
            # input is 1-indexed inclusive
            l = int(op["l"]) - 1
            r = int(op["r"]) - 1
            out.append(st.query(l, r))
        elif t == "update":
            i = int(op["i"]) - 1
            v = int(op["v"])
            st.update(i, v)
        else:
            raise ValueError(f"Unknown operation type: {t}")

    return out


# DO NOT EDIT BELOW THIS LINE
if __name__ == "__main__":
    input_data = json.load(sys.stdin)
    result = solve(input_data)
    json.dump(result, sys.stdout)
