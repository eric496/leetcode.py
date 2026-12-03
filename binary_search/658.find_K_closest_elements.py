"""
Given a sorted array, two integers k and x, find the k closest elements to x in the array. The result should also be sorted in ascending order. If there is a tie, the smaller elements are always preferred.

Example 1:
Input: [1,2,3,4,5], k=4, x=3
Output: [1,2,3,4]

Example 2:
Input: [1,2,3,4,5], k=4, x=-1
Output: [1,2,3,4]
"""


"""
Thought Process:
    1. Search for the window's starting index: Any valid answer is a contiguous
       subarray of length `k`, so the starting index lies in `[0, len(arr) - k]`.
    2. Binary search with Template 2 (`while left < right:`):
       - Compute `mid = left + (right - left) // 2`.
       - Compare `arr[mid]` (left edge of current window) against `arr[mid + k]`
         (the element just outside the right edge, which would enter if we shift
         the window right by 1).
       - If `x - arr[mid] > arr[mid + k] - x`: `arr[mid + k]` is strictly closer
         to `x` than `arr[mid]`, so `mid` cannot be the optimal start. Discard
         `mid` and move right: `left = mid + 1`.
       - Otherwise: `arr[mid]` is closer (or tied, and `arr[mid] <= arr[mid + k]`
         wins ties), so `mid` remains a valid candidate: `right = mid`.
    3. Return `arr[left : left + k]` when `left == right`.

Complexity:
    Time: O(log(n - k) + k) — binary search over `n - k` possible starts,
          followed by slicing `k` elements.
    Space: O(1) extra space (excluding the output slice).
"""


# Solution 1: binary search
class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        left, right = 0, len(arr) - k

        while left < right:
            mid = left + (right - left) // 2

            if x - arr[mid] > arr[mid + k] - x:
                left = mid + 1
            else:
                right = mid

        return arr[left: left + k] 


# Solution 2: two pointers O(n) TC and O(1) SC
class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        left, right = 0, len(arr) - 1

        while right - left >= k:
            dist_left = abs(arr[left] - x)
            dist_right = abs(arr[right] - x)

            if dist_left > dist_right:
                left += 1
            else:
                right -= 1

        return arr[left: right+1]
    
