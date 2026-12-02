"""
A peak element is an element that is greater than its neighbors.
Given an input array nums, where nums[i] ≠ nums[i+1], find a peak element and return its index.
The array may contain multiple peaks, in that case return the index to any one of the peaks is fine.
You may imagine that nums[-1] = nums[n] = -∞.

Example 1:
Input: nums = [1,2,3,1]
Output: 2
Explanation: 3 is a peak element and your function should return the index number 2.

Example 2:
Input: nums = [1,2,1,3,5,6,4]
Output: 1 or 5 
Explanation: Your function can return either index number 1 where the peak element is 2, 
             or index number 5 where the peak element is 6.

Note:
Your solution should be in logarithmic complexity.
"""


"""
Thought Process:
    1. Initialize search boundaries: Set `left = 0` and `right = len(nums) - 1`.
    2. Binary search by slope direction while `left < right`:
       - Compute `mid = left + (right - left) // 2`.
       - Compare `nums[mid]` with `nums[mid + 1]`:
         * If `nums[mid] > nums[mid + 1]`: Descending slope; `mid` itself could
           be a peak, or a peak lies to the left. Set `right = mid`.
         * If `nums[mid] < nums[mid + 1]`: Ascending slope; a peak is
           guaranteed to exist to the right (since `nums[n] = -inf`). Set
           `left = mid + 1`.
    3. Return `left`: When `left == right`, the search converges on a peak index.

Complexity:
    Time: O(log n) — halves the search space on each iteration.
    Space: O(1) — only constant index variables used.
"""


class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        left, right = 0, len(nums) - 1

        while left < right:
            mid = left + (right - left) // 2

            if nums[mid] > nums[mid + 1]:
                right = mid
            else:
                left = mid + 1
        
        return left
      
