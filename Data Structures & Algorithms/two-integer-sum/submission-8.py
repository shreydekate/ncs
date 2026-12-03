class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        m = defaultdict() # k, v = nums[i], i
        # we want to check if target-nums[i] exists in m
        # if so, return m[target-nums[i]] and i
        
        for i in range(len(nums)):
            diff = target-nums[i]
            if diff in m:
                return [m[diff], i]
            m[nums[i]] = i
