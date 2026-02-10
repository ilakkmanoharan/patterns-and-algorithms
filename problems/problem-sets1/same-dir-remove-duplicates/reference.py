"""
Reference solution for: Remove Duplicates In-Place

Same-direction read-write pointers on sorted array.

Time Complexity: O(n)
Space Complexity: O(1)
"""

import json
import sys
from typing import Any, Dict, List


def solve(input_data: Dict[str, Any]) -> int:
    """
    Remove duplicates in-place using same-direction pointers.
    Return count of unique elements.
    """
    nums: List[int] = input_data["nums"]
    if not nums:
        return 0
    write = 1
    for read in range(1, len(nums)):
        if nums[read] != nums[write - 1]:
            nums[write] = nums[read]
            write += 1
    return write


# DO NOT EDIT BELOW THIS LINE
if __name__ == "__main__":
    input_data = json.load(sys.stdin)
    result = solve(input_data)
    json.dump(result, sys.stdout)
