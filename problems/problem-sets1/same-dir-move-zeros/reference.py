"""
Reference solution for: Move Zeros to End

Same-direction read-write pointers: write non-zeros first, then fill zeros.

Time Complexity: O(n)
Space Complexity: O(1)
"""

import json
import sys
from typing import Any, Dict, List


def solve(input_data: Dict[str, Any]) -> List[int]:
    """
    Move zeros to end in-place using same-direction pointers.
    """
    nums: List[int] = input_data["nums"]
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[write] = nums[read]
            write += 1
    for i in range(write, len(nums)):
        nums[i] = 0
    return nums


# DO NOT EDIT BELOW THIS LINE
if __name__ == "__main__":
    input_data = json.load(sys.stdin)
    result = solve(input_data)
    json.dump(result, sys.stdout)
