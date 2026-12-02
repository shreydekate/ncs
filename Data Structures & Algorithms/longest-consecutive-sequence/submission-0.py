class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsSet = set(nums)
        longest = 0

        for n in nums:
            # check if n is the start of a sequence by checking if
            # its n-1 value exists in the set or not
            if (n-1) not in numsSet:
                length = 1
                # checking if n+1 exists in set, then n+2....
                while (n + length) in numsSet:
                    length += 1
                longest = max(length, longest) # choosing maximum
        
        return longest