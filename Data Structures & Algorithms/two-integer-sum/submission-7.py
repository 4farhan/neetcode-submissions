from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Dictionary to store {number: index}
        seen = {}
        
        for i, num in enumerate(nums):
            complement = target - num
            
            # Check if the needed number has already been seen
            if complement in seen:
                return [seen[complement], i]
            
            # Store the current number and its index
            seen[num] = i
