class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # hashmap to store the counts of each element in nums
        counts = {}
        # freq list to store at count i the elements with count i
        # initializing freq w/ len(nums) + 1 empty arrays
        freq = [[] for i in range(len(nums) + 1)]

        for num in nums:
            # the count at elem num in count is, by default, 0 
            #  if this is the first time that elem num has been added 
            #  to the hashmap, or whatever the previous count is + 1
            counts[num] = 1 + counts.get(num, 0)
        for num, count in counts.items():
            # for every single (key, value) pair in counts, insert, in 
            #  freq array, at index count the elem num by appending it 
            #  into the preexisting array at index count
            freq[count].append(num)
        
        results = []
        # for i starting at last index of freq and desending till index 0
        for i in range(len(freq)-1, 0, -1):
            # for elem num in array at freq[i]...
            for num in freq[i]:
                # add elem num to results
                results.append(num)
                # check to see if length of results is equal to k
                # if so, return the top k frequent elements otherwise 
                #  continue till it happens, which is guaranteed to 
                #  happen
                if len(results) == k:
                    return results
            
    