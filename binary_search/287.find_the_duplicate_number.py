"""
Given an array nums containing n + 1 integers where each integer is between 1 and n (inclusive), prove that at least one duplicate number must exist. Assume that there is only one duplicate number, find the duplicate one.

Example 1:
Input: [1,3,4,2,2]
Output: 2

Example 2:
Input: [3,1,3,4,2]
Output: 3

Note:
You must not modify the array (assume the array is read only).
You must use only constant, O(1) extra space.
Your runtime complexity should be less than O(n2).
There is only one duplicate number in the array, but it could be repeated more than once.
"""


"""
Thought Process:
    1. Search the value space `[1, n]`: Set `left = 1` and `right = len(nums) - 1`
       (since `len(nums) == n + 1`, `n = len(nums) - 1`).
    2. Binary search for the lower bound (Template 2):
       - Compute `mid = left + (right - left) // 2`.
       - Count how many elements in `nums` satisfy `num <= mid`.
       - If `count > mid`: Too many elements are `<= mid`, so the duplicate
         lies in `[left, mid]`. Keep `mid` as a candidate: `right = mid`.
       - Otherwise (`count <= mid`): No excess in `[1, mid]`, so the duplicate
         must be in `[mid + 1, right]`: `left = mid + 1`.
    3. Return `left` when `left == right`.

Complexity:
    Time: O(n log n) — O(log n) binary search steps, each doing an O(n) scan.
    Space: O(1) — only constant scalar variables used.
"""


# Pigeonhole Principle: O(nlgn) TC; O(1) SC
class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        left, right = 1, len(nums) - 1

        while left < right:
            mid = left + (right - left) // 2
            count = sum(1 for num in nums if num <= mid)

            if count > mid:
                right = mid
            else:
                left = mid + 1

        return left


# Floyd's Cycle Finding Algorithm (Floyd's Tortoise and Hare Algorithm): O(n) TC; O(1) SC
class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        if not nums:
            return 0

        slow = fast = nums[0]

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            
            if slow == fast:
                break

        slow = nums[0]

        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow
