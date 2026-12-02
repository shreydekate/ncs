'''
You are given an array of integers cost where cost[i] is the cost of taking a step from the ith floor of a staircase.
- cost
- cost[i] is cost of taking step from ith floor of a staircase

After paying the cost, you can step to either the (i + 1)th floor or the (i + 2)th floor.
- after paying cost[i]
- actions:
    - step to (i+1)th floor
    - step to (i+2)th floor

You may choose to start at the index 0 or the index 1 floor.
- starting
- actions:
    - start at index 0 (i = 0)
    - start at index 1 (i = 1)

Return the minimum cost to reach the top of the staircase, i.e. just past the last index in cost.
- trying to find the minimum cost of reaching the top of the staircase
- n = len(cost)
- cost[i, n-1]
- we end at n, NOT n-1

Example: 
    cost = [1, 2, 3]
    n = len(cost) = 3

    - start at index 0:
        - minCost = 1 
        - actions: 
            - choose (0+1)th index, if 0+1 < 3 : valid
            - choose (0+2)th index, if 0+2 < 3 : valid
    - start at index 1:
        - minCost = 2
        - actions: 
            - choose (1+1)th index, if 1+1 < 3 : valid
            - choose (1+2)th index, if 1+2 < 3 : invalid, recursive call would terminate here


Inputs: 
    - costs = cost, 
    - cost[i] = cost at i-th position

Actions: 
    - start at index 0 (i = 0)
        - step to (i+1)th floor, if i+1 < n, else terminate and return
        - step to (i+2)th floor, if i+2 < n, else terminate and return
    - start at index 1 (i = 1)
        - step to (i+1)th floor, if i+1 < n, else terminate and return
        - step to (i+2)th floor, if i+2 < n, else terminate and return

Notes:
    - might be using a simple greedy approach - wonder if it'll work... XXXXXXX
    - we don't know if cost is sorted or ordered

Outputs: 
    - minimum cost

Constraints:
    - 2 < len(cost) <= 100
    - 0 <= cost[i] <= 100

'''
# from functools import cache

class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:

        # @cache
        memo = [-1] * len(cost)

        def climbingStairs(i: int) -> int:
            if i >= len(cost):
                return 0
            
            if memo[i] != -1:
                return memo[i]

            memo[i] = cost[i] + min(climbingStairs(i + 1), climbingStairs(i + 2))
            
            return memo[i]
        
        return min(climbingStairs(0), climbingStairs(1))




        