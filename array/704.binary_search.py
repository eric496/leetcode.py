"""
Given a sorted (in ascending order) integer array nums of n elements and a target value, write a function to search target in nums. If target exists, then return its index, otherwise return -1.

Example 1:
Input: nums = [-1,0,3,5,9,12], target = 9
Output: 4
Explanation: 9 exists in nums and its index is 4

Example 2:
Input: nums = [-1,0,3,5,9,12], target = 2
Output: -1
Explanation: 2 does not exist in nums so return -1

Note:
You may assume that all elements in nums are unique.
n will be in the range [1, 10000].
The value of each element in nums will be in the range [-9999, 9999].
"""


"""
Thought Process:
    1. Define inclusive search boundaries: Initialize `left = 0` and
       `right = len(nums) - 1`.
    2. Halve the search range while `left <= right`:
       - Compute midpoint `mid = left + (right - left) // 2` (prevents integer
         overflow in fixed-width languages and cleanly finds the center).
       - If `nums[mid] == target`: Target found; return `mid`.
       - If `nums[mid] < target`: Target can only lie in the right half, so
         advance `left = mid + 1`.
       - If `nums[mid] > target`: Target can only lie in the left half, so
         shrink `right = mid - 1`.
    3. Handle missing target: If the loop exits (`left > right`), the search
       interval is empty and `target` does not exist; return `-1`.

Complexity:
    Time: O(log n) — search interval halves on every iteration.
    Space: O(1) — only three index variables (`left`, `right`, `mid`) used.
"""


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                right = mid - 1
            else:
                left = mid + 1
        
        return -1
