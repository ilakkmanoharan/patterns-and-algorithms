"""
Reference solution for: Find Duplicate via Floyd Cycle

Floyd's cycle detection with fast-slow pointers on array indices.

Time Complexity: O(n)
Space Complexity: O(1)
"""

import json
import sys
from typing import Any, Dict, List


def solve(input_data: Dict[str, Any]) -> int:
    """
    Find duplicate using Floyd's cycle detection.
    Treat nums[i] as next pointer (0-indexed: nums[i]-1 for next).
    """
    nums: List[int] = input_data["nums"]
    slow = fast = 0
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break
    find = 0
    while find != slow:
        find = nums[find]
        slow = nums[slow]
    return find


# DO NOT EDIT BELOW THIS LINE
if __name__ == "__main__":
    input_data = json.load(sys.stdin)
    result = solve(input_data)
    json.dump(result, sys.stdout)
