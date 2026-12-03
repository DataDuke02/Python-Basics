from collections import Counter
from typing import List

class Solution:
    def findShortestSubArray(self, nums: List[int]) -> int:
        first_seen = {}
        count = Counter()
        degree = 0
        min_length = 0

        for i, num in enumerate(nums):
            # Record the first index where this number appears
            if num not in first_seen:
                first_seen[num] = i
            
            count[num] += 1
            
            # If we find a new maximum frequency, update degree and min_length
            if count[num] > degree:
                degree = count[num]
                min_length = i - first_seen[num] + 1
            # If this number ties the current degree, take the shorter subarray
            elif count[num] == degree:
                min_length = min(min_length, i - first_seen[num] + 1)

        return min_length
