class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # three conditions to meet/check:
        #   only adding in an open parenthesis if openNum < n
        #   closeNum < openNum
        #   valid IIF openNum == closed == n

        stack = []
        result = []

        def backtrack(openNum, closeNum):
            if openNum == closeNum == n:
                result.append("".join(stack))
                return
            
            if openNum < n:
                stack.append("(")
                backtrack(openNum + 1, closeNum)
                stack.pop()
            
            if closeNum < openNum:
                stack.append(")")
                backtrack(openNum, closeNum + 1)
                stack.pop()
            
        backtrack(0, 0)
        return result
