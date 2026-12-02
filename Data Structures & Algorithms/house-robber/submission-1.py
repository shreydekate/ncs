'''

You are given an integer array nums where nums[i] represents the amount of money the ith house has.
- Inputs:
    - nums
    - nums[i] = amount of money in the ith house

The houses are arranged in a straight line, i.e. the ith house is the neighbor of the (i-1)th and (i+1)th house.
- Implications:
    - ith house has 2 neighbors:
        - (i-1)th house
        - (i+1)th house

You are planning to rob money from the houses, but you cannot rob two adjacent houses because the security system will automatically alert the police if two adjacent houses were both broken into.
- Implications:
    - cannot rob from two adjacent houses
    - if ith house was robbed, (i-1)th and (i+1)th houses can't be robbed

Return the maximum amount of money you can rob without alerting the police.
- Output:
    - return the max amount of money you can rob


Constraints:
- 1 <= nums.length <= 100
    - if there's only one element, return
    - if there's two elements, return the max of the two
    - if there's three elements, we check the sum of indices 0 and 2, or only index 1, and take the max
- 0 <= nums[i] <= 100



Example 1:
- Input: nums = [1,1,3,3]
- Output: 4
- Notes:
    - house robber maxed by taking either index 0, 2 or 1, 3 
    - 1 + 3 = 4

Example 2:
- Input: nums = [2,9,8,3,6]
- Output: 16
- Notes:
    - house robber maxed by choosing index 0, 2, 4 
    - 2 + 8 + 6 = 16

Example 2:
- Input: nums = [2,9,8,3,6]
- Output: 16
- Notes:
    - nums[0] = 2 
    - actions: 
        - add nums[0] to sum 
            - we cannot take nums[0-1] (invalid input)
            - we cannot take nums[0+1] (because we included nums[0])
        - skip nums[0] and proceed to the next index
            - we can add nums[0+1] to the sum
                - add nums[1] to sum
                    - we cannot take nums[1-1] (because we included nums[1])
                    - we cannot take nums[1+1] (because we included nums[1])
            - we can skip nums[0+1]
                - we a


- Generalized potential algorithm:
    - nums = []
    - i = index
    - actions: 
        - add nums[i] to sum 
            - we cannot take nums[i-1]
            - we cannot take nums[i+1]
        - skip nums[i] and proceed to the next index
            - we can add nums[i-1] to the sum
            - we can add nums[i+1] to the sum
            - we can skip nums[i+1]
        - one thing to check is if i-1, i, and i+1 are within bounds
        - we also want to work towards getting the maximum sum
        - bounds: [0, len(nums)]


'''

from functools import cache

class Solution:
    def rob(self, nums: List[int]) -> int:

        n = len(nums)

        memo = [-1] * (n+1)

        # @cache
        def calculateMax(i: int) -> int:
            if i >= n:
                return 0
            
            if memo[i] == -1:
                memo[i] = max(calculateMax(i+1), nums[i] + calculateMax(i + 2))
            
            return memo[i]
        
        return calculateMax(0)
    








        