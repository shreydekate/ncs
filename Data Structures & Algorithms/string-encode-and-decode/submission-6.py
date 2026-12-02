class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for s in strs:
            result += str(len(s)) + "#" + s
        return result

    def decode(self, s: str) -> List[str]:
        # defining 2 vars on one line, respectively
        # result = []
        # i = 0
        result, i = [], 0

        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            # length = parsed int in str from [i, j)
            length = int(s[i:j])
            # appending to result the string parsed from [j+1, j+1+length)
            result.append(s[j+1 : j+1+length])
            # update i to be j + 1 + length
            i = j + 1 + length
        
        return result
