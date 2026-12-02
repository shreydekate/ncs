'''

Given two strings text1 and text2, return the length of the longest common subsequence between the two strings if 
    one exists, otherwise return 0.

    Inputs: 
        - text1 : string
        - text2 : string

A subsequence is a sequence that can be derived from the given sequence by deleting some or no elements without
    changing the relative order of the remaining characters.

    Note:
        - subsequence is a sequence derived from the given sequence
        - relative order must stay the same
        - Implication:
            - there can be characters between characters in a longest subsequence,
                but the character indices should be strictly increasing

    For example, "cat" is a subsequence of "crabt".

A common subsequence of two strings is a subsequence that exists in both strings.

    Note:
        - common subsequence is found in both strings
        - this is the ending criteria


Inputs: 
    - text1 : string
   - text2 : string

Actions:
    -

'''


class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        memo = {}

        def dfs(i: int, j: int): 
            if i == len(text1) or j == len(text2):
                return 0
            
            if (i, j) in memo:
                return memo[(i, j)]
            
            if text1[i] == text2[j]:
                memo[(i, j)] = 1 + dfs(i + 1, j + 1)
            else:
                memo[(i, j)] = max(dfs(i + 1, j), dfs(i, j+1))

            return memo[(i, j)]
        
        return dfs(0, 0)


        