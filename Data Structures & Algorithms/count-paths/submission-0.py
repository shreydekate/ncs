'''

Inputs:
    - m : rows in grid
    - n : cols in grid

Notes:
    - start : grid[0][0]
    - end : grid[m-1][n-1]

Actions:
    - go down
    - go right

Outputs:
    - res : an int that's the number of possible unique paths from start to end



Example 1:
- Input: m = 3, n = 6
- Output: 21

Tracethrough:
    - start at grid[0][0]
    - actions:
        - go down => grid[1][0]
            - actions:
                - if within bounds of [0, ..., n-1]
                    - go down
                - if within bounds of [0, ..., m-1]
                    - go right
        - go right => grid[0][1]
            - actions:
                - if within bounds of [0, ..., n-1]
                    - go down
                - if within bounds of [0, ..., m-1]
                    - go right
        - if at grid[n-1][m-1] return 1 as that's a unique path we've found

This is a recurrence relation
This can be implemented using recursion
To optimize this further so we're not doing 2 ^ (m + n) recursive calls and repeating calculations we've 
    already done, we can use a 2D dynamic programming approach.
I will use a top-down, memoization approach to store precomputed paths.
I will use the @cache decorator in Python to simplify the code.

Overall time complexity:
    - Treating each recursive call as a number, we have O(1) time complexity per recursive call
    - Since the cache will have at most m * n possible states, as we will be exploring every possible path,
        that will be O(m * n) TC
    - Total: O(m * n) * O(1) = O(m * n)

'''

from functools import cache

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:

        memo = [[-1] * n for _ in range(m)]

        # @cache
        def calculatePaths(i: int, j: int) -> int:
            if i == m-1 and j == n-1:
                return 1
            
            if i >= m or j >= n:
                return 0
            
            if memo[i][j] == -1:
                memo[i][j] = calculatePaths(i+1, j) + calculatePaths(i, j+1)

            return memo[i][j]

        return calculatePaths(0, 0)




