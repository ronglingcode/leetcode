"""LeetCode 1: Two Sum.

https://leetcode.com/problems/two-sum/
Pattern: Hash Map
"""

from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff in seen:
                return [seen[diff], i]
            seen[diff] = i
