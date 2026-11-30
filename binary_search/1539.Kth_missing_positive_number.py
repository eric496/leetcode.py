"""
Given an array arr of positive integers sorted in a strictly increasing order, and an integer k.
Find the kth positive integer that is missing from this array.

Example 1:
Input: arr = [2,3,4,7,11], k = 5
Output: 9
Explanation: The missing positive integers are [1,5,6,8,9,10,12,13,...]. The 5th missing positive integer is 9.

Example 2:
Input: arr = [1,2,3,4], k = 2
Output: 6
Explanation: The missing positive integers are [5,6,7,...]. The 2nd missing positive integer is 6.

Constraints:
1 <= arr.length <= 1000
1 <= arr[i] <= 1000
1 <= k <= 1000
arr[i] < arr[j] for 1 <= i < j <= arr.length
"""


"""
Thought Process:
    1. Count missing numbers before index `i`: Without missing integers,
       `arr[i]` would equal `i + 1`, so `arr[i] - (i + 1)` integers are missing
       before `arr[i]`.
    2. Binary search for the lower bound (Template 2): Set `left = 0` and
       `right = len(arr)` (exclusive upper bound handles cases where the kth
       missing number lies beyond `arr[-1]`).
    3. Converge on the first index where `missing >= k`:
       - If `arr[mid] - (mid + 1) >= k`, set `right = mid` (keep `mid` as a
         candidate boundary).
       - Otherwise, set `left = mid + 1`.
    4. Compute final value: Exactly `left` array elements precede the kth
       missing positive integer, so return `left + k`.

Complexity:
    Time: O(log n) — halves the search space on each iteration.
    Space: O(1) — only constant index variables used.
"""


class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        left, right = 0, len(arr)

        while left < right:
            mid = left + (right - left) // 2

            if arr[mid] - (mid + 1) >= k:
                right = mid
            else:
                left = mid + 1

        return left + k
                
        return lo + k
