"""
Reference solution for: Middle Element via Fast-Slow

Fast-slow pointers: slow advances 1, fast advances 2.

Time Complexity: O(n)
Space Complexity: O(1)
"""

import json
import sys
from typing import Any, Dict, List


def solve(input_data: Dict[str, Any]) -> int:
    """
    Return middle element using fast-slow pointer technique.
    """
    nums: List[int] = input_data["nums"]
    slow, fast = 0, 0
    while fast + 2 < len(nums):
        slow += 1
        fast += 2
    return nums[slow]


# DO NOT EDIT BELOW THIS LINE
if __name__ == "__main__":
    input_data = json.load(sys.stdin)
    result = solve(input_data)
    json.dump(result, sys.stdout)
