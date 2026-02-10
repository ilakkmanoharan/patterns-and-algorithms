"""
Reference solution for: Is Array Palindrome

Left–right pointers converging from both ends.

Time Complexity: O(n)
Space Complexity: O(1)
"""

import json
import sys
from typing import Any, Dict, List


def solve(input_data: Dict[str, Any]) -> bool:
    """
    Check if array is palindrome using left–right pointers.
    """
    arr: List[str] = input_data["arr"]
    left, right = 0, len(arr) - 1
    while left < right:
        if arr[left] != arr[right]:
            return False
        left += 1
        right -= 1
    return True


# DO NOT EDIT BELOW THIS LINE
if __name__ == "__main__":
    input_data = json.load(sys.stdin)
    result = solve(input_data)
    json.dump(result, sys.stdout)
