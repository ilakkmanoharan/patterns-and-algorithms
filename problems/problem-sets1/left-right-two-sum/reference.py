"""
Reference solution for: Two Sum in Sorted Array

Left–right pointers moving inward on a sorted array.

Time Complexity: O(n)
Space Complexity: O(1)
"""

import json
import sys
from typing import Any, Dict, List


def solve(input_data: Dict[str, Any]) -> bool:
    """
    Check if any two distinct elements sum to target using left–right pointers.
    """
    nums: List[int] = input_data["nums"]
    target: int = input_data["target"]
    left, right = 0, len(nums) - 1
    while left < right:
        s = nums[left] + nums[right]
        if s == target:
            return True
        if s < target:
            left += 1
        else:
            right -= 1
    return False


# DO NOT EDIT BELOW THIS LINE
if __name__ == "__main__":
    input_data = json.load(sys.stdin)
    result = solve(input_data)
    json.dump(result, sys.stdout)
