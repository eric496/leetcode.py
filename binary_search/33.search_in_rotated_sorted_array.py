"""
Suppose an array sorted in ascending order is rotated at some pivot unknown to you beforehand.
(i.e., [0,1,2,4,5,6,7] might become [4,5,6,7,0,1,2]).
You are given a target value to search. If found in the array return its index, otherwise return -1.
You may assume no duplicate exists in the array.
Your algorithm's runtime complexity must be in the order of O(log n).

Example 1:
Input: nums = [4,5,6,7,0,1,2], target = 0
Output: 4

Example 2:
Input: nums = [4,5,6,7,0,1,2], target = 3
Output: -1
"""


"""Search for target in a rotated sorted array with distinct integers in O(log n) time.

Thought Process:
    1. Initialize inclusive search boundaries: Set `left = 0` and
       `right = len(nums) - 1`.
    2. Halve the search range while `left <= right`:
       - Compute `mid = left + (right - left) // 2`. If `nums[mid] == target`,
         return `mid`.
       - Identify which half is strictly sorted:
         * If `nums[left] <= nums[mid]`, the left half `[left..mid]` is sorted.
           Check if `nums[left] <= target < nums[mid]`; if so, search left
           (`right = mid - 1`), otherwise search right (`left = mid + 1`).
         * Otherwise, the right half `[mid..right]` is sorted. Check if
           `nums[mid] < target <= nums[right]`; if so, search right
           (`left = mid + 1`), otherwise search left (`right = mid - 1`).
    3. Return `-1` if the loop exits without finding `target`.

Complexity:
    Time: O(log n) — eliminates half of the remaining elements on every step.
    Space: O(1) — only three index variables (`left`, `right`, `mid`) used.
"""


from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] == target:
                return mid

            # Left half [left..mid] is strictly sorted
            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            # Right half [mid..right] is strictly sorted
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1
