class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = [] # pair: [temp, index]

        # enumerate: index, value for temperatures list
        for i, t in enumerate(temperatures):
            # while the stack is not empty and the temperature is greater 
            #  that the temperature in the stack's last position, do...
            while stack and t > stack[-1][0]:
                # pop from the stack the temp, index pair
                stackT, stackI = stack.pop()
                # in result at index stack index, insert diff between temp 
                #  index and stack index to calculate the correct number 
                #  of days
                result[stackI] = i - stackI
            # add temp, index pair to stack otherwise
            stack.append([t, i])
        return result