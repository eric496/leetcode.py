"""
Koko loves to eat bananas.  There are N piles of bananas, the i-th pile has piles[i] bananas.  The guards have gone and will come back in H hours.
Koko can decide her bananas-per-hour eating speed of K.  Each hour, she chooses some pile of bananas, and eats K bananas from that pile.  If the pile has less than K bananas, she eats all of them instead, and won't eat any more bananas during this hour.
Koko likes to eat slowly, but still wants to finish eating all the bananas before the guards come back.
Return the minimum integer K such that she can eat all the bananas within H hours.

Example 1:
Input: piles = [3,6,7,11], H = 8
Output: 4

Example 2:
Input: piles = [30,11,23,4,20], H = 5
Output: 30

Example 3:
Input: piles = [30,11,23,4,20], H = 6
Output: 23

Note:
1 <= piles.length <= 10^4
piles.length <= H <= 10^9
1 <= piles[i] <= 10^9
"""


"""
Thought Process:
    1. Identify the monotonic search space: A faster eating speed `k` can only
       decrease or maintain the total hours needed, creating a monotonic
       [False, ..., False, True, ..., True] feasibility pattern.
    2. Set the search boundaries:
       - `left = 1`: Minimum valid speed (avoids division by zero).
       - `right = max(piles)`: Maximum useful speed, since Koko can eat at most
         one pile per hour and `len(piles) <= h` is guaranteed.
    3. Binary search for the lower bound (first True):
       - Compute `mid = left + (right - left) // 2` as the candidate speed.
       - Calculate `hours = sum(math.ceil(pile / mid) for pile in piles)` to
         find total hours needed at speed `mid`.
       - If `hours <= h`, `mid` is fast enough (and could be the minimum), so
         shrink the upper bound: `right = mid`.
       - Otherwise (`hours > h`), `mid` is too slow, so discard it and search
         faster speeds: `left = mid + 1`.
    4. Return `left`: When `left == right`, the loop converges on the smallest
       feasible eating speed.

Complexity:
    Time: O(n log M) — where n = len(piles) and M = max(piles).
    Space: O(1) — only constant scalar variables used.
"""


import math


class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        left, right = 1, max(piles)

        while left < right:
            mid = left + (right - left) // 2
            hours = sum(math.ceil(pile / mid) for pile in piles)

            if hours <= h:
                right = mid
            else:
                left = mid + 1

        return left
